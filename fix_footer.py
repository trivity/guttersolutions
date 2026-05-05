import glob
import re

files = glob.glob('*.html')

# We want to remove any line containing <!-- <li><a href="gallery.html"
# Or anything that looks like <!-- <!-- ... --> --> --> with gallery.html
# Let's just remove the entire line if it contains 'href="gallery.html"' and 'Gallery' and is commented out
gallery_re = re.compile(r'^\s*<!--.*?gallery\.html.*?-->\s*$', re.MULTILINE)
# Sometimes it might not be the whole line, so we can also just replace `<!-- <!-- <!-- <li><a href="gallery.html" class="hover:text-glight transition">Gallery</a></li> --> --> -->` with empty string.
# A simpler regex to kill the whole line if it contains `gallery.html` inside comments:
gallery_comment_re = re.compile(r'<!--.*href="gallery\.html".*?-->', re.IGNORECASE)

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Clean up the malformed comments
    # Also clean up any lingering --> -->
    content = re.sub(r'<!--.*href="gallery\.html".*?-->[ \t\-]*>+', '', content) # just in case
    content = re.sub(r'<!--.*?href="gallery\.html".*?-->', '', content)
    
    # And fix any leftover "-->" or "--> -->" sitting alone on a line near Quick Links
    content = re.sub(r'(?m)^\s*(?:<!--\s*)*-->\s*$', '', content)
    content = re.sub(r'-->\s*-->\s*-->', '', content)
    content = re.sub(r'-->\s*-->', '', content)

    # Change height: 403px; to bottom: 0;
    content = content.replace('height: 403px;', 'bottom: 0;')
    # There is also a height: 403px in some files. Just replace it.

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Fixed footer line and cleaned up gallery comments.")
