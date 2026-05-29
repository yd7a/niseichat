import re

def parse_md(path):
    with open(path) as f:
        text = f.read()
    blocks = {}
    sections = re.split(r'\n## ', text)
    for section in sections[1:]:
        lines = section.strip().split('\n')
        key = lines[0].strip()
        content_lines = []
        for line in lines[1:]:
            if line.startswith('---'):
                break
            content_lines.append(line)
        content = '\n'.join(content_lines).strip()
        if key:
            blocks[key] = content
    return blocks

def md_to_html(content):
    lines = content.split('\n')
    if all(l.strip().startswith('- ') or l.strip() == '' for l in lines if l.strip()):
        items = [l.strip()[2:] for l in lines if l.strip().startswith('- ')]
        return ''.join(f'<li>{item}</li>' for item in items)
    return content

def apply_to_html(html_path, blocks):
    with open(html_path) as f:
        html = f.read()
    for key, value in blocks.items():
        pattern = rf'<!-- :{key} -->.*?<!-- :/{key} -->'
        replacement = f'<!-- :{key} -->{md_to_html(value)}<!-- :/{key} -->'
        new_html, count = re.subn(pattern, replacement, html, flags=re.DOTALL)
        if count:
            html = new_html
            print(f'  updated: {key}')
        else:
            print(f'  skipped (marker not found): {key}')
    with open(html_path, 'w') as f:
        f.write(html)

if __name__ == '__main__':
    blocks = parse_md('content.md')
    apply_to_html('index.html', blocks)
    print('done')
