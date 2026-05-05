import re

files_to_update = ['about.html', 'contact.html']

for file in files_to_update:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The pattern to match the icon containers
    # We want to replace the complex triangle background with a simple green square
    pattern = re.compile(
        r'<div class="relative w-20 h-20 md:w-24 md:h-24 mb-5(.*?)">\s*'
        r'<div class="absolute inset-0 dark-tri bg-dteal"></div>\s*'
        r'<div class="absolute top-0 right-0 w-2/5 h-2/5 green-accent-tri bg-glight"></div>\s*'
        r'<div class="absolute top-2\.5 left-2\.5 md:top-4 md:left-4">(<svg.*?</svg>)</div>\s*'
        r'</div>', re.DOTALL)
    
    # Replacement string
    # We use bg-glight for the green square and center the svg
    # The user asked for "same green as in the trianlge". bg-glight is the green one. 
    # Or maybe bg-dteal? We will use bg-glight.
    replacement = r'<div class="w-16 h-16 md:w-20 md:h-20 mb-5 bg-glight flex items-center justify-center rounded shadow-sm">\n          \2\n        </div>'
    
    # Actually, in contact.html the outer div might not have mb-5 in one place, wait:
    # <div class="relative w-20 h-20 md:w-24 md:h-24"><div class="absolute inset-0 dark-tri bg-dteal"></div>...
    # It has no mb-5 in contact.html! Let's make the regex more flexible.
    
    pattern2 = re.compile(
        r'<div class="relative w-20 h-20 md:w-24 md:h-24(.*?)[ ]*">\s*'
        r'<div class="absolute inset-0 dark-tri bg-dteal"></div>\s*'
        r'<div class="absolute top-0 right-0 w-2/5 h-2/5 green-accent-tri bg-glight"></div>\s*'
        r'<div class="absolute top-2\.5 left-2\.5 md:top-4 md:left-4">(<svg.*?</svg>)</div>\s*'
        r'</div>', re.DOTALL)
        
    def replacer(match):
        extra_classes = match.group(1).strip() # like 'mb-5'
        svg = match.group(2)
        # return a simple square
        classes = f"w-16 h-16 md:w-20 md:h-20 bg-glight flex items-center justify-center rounded-md {extra_classes}".strip()
        return f'<div class="{classes}">\n          {svg}\n        </div>'

    new_content = pattern2.sub(replacer, content)
    
    # Just in case, let's also support the old format if we missed it
    with open(file, 'w', encoding='utf-8') as f:
        f.write(new_content)

print("Updated icons in about.html and contact.html")
