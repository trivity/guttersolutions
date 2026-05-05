import os
import glob
import re

files = glob.glob('*.html')

nav_desktop_re = re.compile(r'<li><a href="gallery\.html"(.*?)>Gallery</a></li>')
nav_mobile_re = re.compile(r'<li><a href="gallery\.html" class="(.*?)">Gallery</a></li>')
footer_quicklinks_re = re.compile(r'<li><a href="gallery\.html" class="(.*?)">Gallery</a></li>')
gallery_btn_re = re.compile(r'<div class="text-center">\s*<a href="gallery\.html" class="btn-primary[^>]*>View All Gallery</a>\s*</div>')
footer_privacy_re = re.compile(r'<p>Privacy Policy &nbsp;\|&nbsp; Disclaimer</p>')

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Comment out gallery links
    content = nav_desktop_re.sub(r'<!-- <li><a href="gallery.html"\1>Gallery</a></li> -->', content)
    content = nav_mobile_re.sub(r'<!-- <li><a href="gallery.html" class="\1">Gallery</a></li> -->', content)
    content = footer_quicklinks_re.sub(r'<!-- <li><a href="gallery.html" class="\1">Gallery</a></li> -->', content)
    
    # Comment out gallery button
    content = gallery_btn_re.sub(r'<!-- <div class="text-center">\n      <a href="gallery.html" class="btn-primary inline-flex items-center justify-center font-exo font-bold h-[52px] px-[25px] rounded-[5px] text-base capitalize">View All Gallery</a>\n    </div> -->', content)
    
    # Update Footer links
    new_footer = '<p><a href="privacy-policy.html" class="hover:text-glight transition">Privacy Policy</a> &nbsp;|&nbsp; <a href="disclaimer.html" class="hover:text-glight transition">Disclaimer</a></p>'
    content = footer_privacy_re.sub(new_footer, content)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
        
print("Updated all HTML files.")
