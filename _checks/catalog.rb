# Run from the portfolio checkout. Only --write changes sibling repositories.
require 'yaml'
require 'json'
require 'cgi'
require 'date'
require 'uri'

root = File.expand_path('../..', __dir__)
tools = YAML.safe_load_file(File.join(__dir__, '../_data/tools.yml'), permitted_classes: [Date, Time])
by_id = tools.to_h { |t| [t.fetch('id'), t] }
abort 'Duplicate tool ID or URL' unless [by_id.size, tools.map { |t| t['url'] }.uniq.size].all? { |n| n == tools.size }

# Require one story per catalog entry before writing any generated app files.
stories = Dir.glob(File.join(__dir__, '../_tool_projects/*.md')).map { |file| File.basename(file, '.md') }
missing = by_id.keys - stories
extra = stories - by_id.keys
abort "Missing _tool_projects pages: #{missing.join(', ')}" unless missing.empty?
abort "Unknown _tool_projects pages: #{extra.join(', ')}" unless extra.empty?

# Each app ships a local copy. No network request or sibling checkout needed to build.
templates = {
  'clip-path' => 'src/components/tool.vue',
  'colors' => 'app/pages/index.vue',
  'launcher' => 'public/index.html',
  'text' => 'src/page.template',
  'longboardsetup' => 'pages/index.vue',
  'mijn-tic-en-ik' => 'app/app.vue'
}
write = ARGV.delete('--write')
requested = ARGV.empty? ? by_id.keys : ARGV
escape = CGI.method(:escapeHTML)
work = 'https://mvaneijgen.nl/work/'

requested.each do |id|
  t = by_id.fetch(id)
  url = URI(t.fetch('url'))
  abort "Invalid ID or URL for #{id}" unless id.match?(/\A[a-z0-9-]+\z/) && url.is_a?(URI::HTTPS) && url.to_s.end_with?('/')
  abort "Invalid related links for #{id}" if t['related'].include?(id) || t['related'].uniq != t['related']
  schema = {
    '@context' => 'https://schema.org', '@type' => 'WebApplication', '@id' => "#{url}#app",
    name: t.fetch('title'), url: url.to_s, description: t.fetch('description'),
    image: URI.join(url.to_s, t.fetch('image')).to_s, inLanguage: t.fetch('lang'),
    applicationCategory: t.fetch('category'), operatingSystem: 'Any',
    author: { '@type' => 'Person', name: 'Mitchel van Eijgen', url: 'https://mvaneijgen.nl/' },
    isPartOf: { '@type' => 'CollectionPage', '@id' => work }
  }
  nl = t['lang'] == 'nl'
  links = t['related'].map do |other|
    entry = by_id.fetch(other)
    %(<a href="#{escape.call(entry['url'])}">#{escape.call(entry['title'])}</a>)
  end
  links << %(<a href="#{work}##{id}">#{nl ? 'Alle projecten' : 'All projects'}</a>)
  links << '<a href="https://mvaneijgen.nl/">Mitchel van Eijgen</a>' if %w[filters longboardsetup mijn-tic-en-ik].include?(id)
  label = (nl ? 'Over ' : 'How to use ') + escape.call(t['title'])
  guide = <<~HTML.chomp
    <details class="tool-guide">
      <summary>#{label}</summary>
      <p>#{escape.call(t.fetch('description'))}</p>
      <p>#{escape.call(t.fetch('example'))}</p>
      <h2>#{escape.call(t.fetch('question'))}</h2>
      <p>#{escape.call(t.fetch('answer'))}</p>
      <p>#{links.join(' · ')}</p>
    </details>
  HTML
  directory = File.join(root, id)
  files = {}
  template = templates.fetch(id, 'index.html')
  blocks = { template => { 'guide' => guide } }
  blocks['app/spa-loading-template.html'] = { 'guide' => guide } if id == 'mijn-tic-en-ik'
  if %w[colors mijn-tic-en-ik longboardsetup].include?(id)
    files['work.json'] = JSON.pretty_generate(schema) + "\n"
  else
    head = id == 'clip-path' ? 'index.html' : template
    blocks[head] ||= {}
    blocks[head]['schema'] = %(<script type="application/ld+json">#{JSON.generate(schema).gsub('<', '\\u003c')}</script>)
  end
  blocks.each do |path, replacements|
    html = File.read(File.join(directory, path))
    replacements.each do |name, content|
      pattern = /^( *)<!-- work:#{name} -->.*?<!-- \/work:#{name} -->/m
      abort "Expected one work:#{name} block in #{id}/#{path}" unless html.scan(pattern).size == 1
      html.sub!(pattern) do
        pad = Regexp.last_match(1)
        ["<!-- work:#{name} -->", *content.lines(chomp: true), "<!-- /work:#{name} -->"].map { |line| pad + line }.join("\n")
      end
    end
    files[path] = html
  end
  files.each do |path, content|
    target = File.join(directory, path)
    next if File.exist?(target) && File.read(target) == content
    abort "#{id}/#{path} out of sync. Run ruby _checks/catalog.rb --write #{id}" unless write
    File.write(target, content)
    puts "Updated #{id}/#{path}"
  end
end
puts "#{requested.size} Work entries checked"
