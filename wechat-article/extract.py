"""Extract WeChat article content from fetched HTML page (stdin)."""
import sys, re, html as html_mod, json

content = sys.stdin.read()

def extract_var(name):
    """Extract a JS variable, handling htmlDecode() wrapper if present."""
    # var xxx = htmlDecode("...") or var xxx = '...'
    m = re.search(r'var ' + name + r'\s*=\s*(?:htmlDecode\()?[\'"]([^\'"]+)[\'"]\)?', content)
    if m:
        return html_mod.unescape(m.group(1))
    return None

# --- Metadata ---
title = extract_var('msg_title')
desc = extract_var('msg_desc')
author = extract_var('nickname')
ct_m = re.search(r'var ct\s*=\s*"([^"]+)"', content)

result = {}
if title:
    result['title'] = title
if desc:
    result['description'] = desc
if author:
    result['author'] = author
if ct_m:
    import datetime
    result['timestamp'] = str(datetime.datetime.fromtimestamp(int(ct_m.group(1))))

# --- Body ---
rich = re.search(r'id="js_content"[^>]*>(.*?)</div>\s*<script', content, re.DOTALL)
if rich:
    text = rich.group(1)
    # Replace common block tags with newlines
    text = re.sub(r'</?(?:p|div|section|h[1-6]|li|br|blockquote|tr|td)[^>]*>', '\n', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = html_mod.unescape(text)
    text = re.sub(r'&nbsp;', ' ', text)
    # Clean up excessive whitespace
    text = re.sub(r'[ \t]+\n', '\n', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    result['body'] = text.strip()

print(json.dumps(result, ensure_ascii=False, indent=2))
