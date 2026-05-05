import re

with open('about.html', 'r', encoding='utf-8') as f:
    about_html = f.read()

# Extract from top to end of PAGE HERO
head_nav_hero_match = re.search(r'(.*?<!-- PAGE HERO -->.*?<section.*?</section>)', about_html, re.DOTALL)
if not head_nav_hero_match:
    print("Could not parse head/nav/hero")
    exit(1)
head_nav_hero = head_nav_hero_match.group(1)

# Extract from CONTACT FORM to end
contact_footer_match = re.search(r'(<!-- ══ CONTACT FORM ══ -->.*)', about_html, re.DOTALL)
if not contact_footer_match:
    print("Could not parse contact/footer")
    exit(1)
contact_footer = contact_footer_match.group(1)

# Generate Privacy Policy
privacy_hero = head_nav_hero.replace('About <span class="text-gdark">Us</span>', 'Privacy <span class="text-gdark">Policy</span>')
privacy_hero = privacy_hero.replace('<title>About Us – Gutter Clear Solutions</title>', '<title>Privacy Policy – Gutter Clear Solutions</title>')

privacy_content = """
<section class="py-12 md:py-20 px-4 md:px-8 max-w-[1200px] mx-auto text-black font-poppins space-y-6">
    <h2 class="font-ubuntu font-bold text-3xl mb-4">Privacy Policy</h2>
    <p>Last updated: 2026</p>
    <p>This Privacy Policy describes Our policies and procedures on the collection, use and disclosure of Your information when You use the Service and tells You about Your privacy rights and how the law protects You.</p>
    <h3 class="font-ubuntu font-bold text-2xl mt-8 mb-2">Information Collection and Use</h3>
    <p>We collect several different types of information for various purposes to provide and improve our Service to you.</p>
    <h3 class="font-ubuntu font-bold text-2xl mt-8 mb-2">Contact Us</h3>
    <p>If you have any questions about this Privacy Policy, You can contact us.</p>
</section>
"""

with open('privacy-policy.html', 'w', encoding='utf-8') as f:
    f.write(privacy_hero + "\n" + privacy_content + "\n" + contact_footer)

# Generate Disclaimer
disclaimer_hero = head_nav_hero.replace('About <span class="text-gdark">Us</span>', 'Disclaimer')
disclaimer_hero = disclaimer_hero.replace('<title>About Us – Gutter Clear Solutions</title>', '<title>Disclaimer – Gutter Clear Solutions</title>')

disclaimer_content = """
<section class="py-12 md:py-20 px-4 md:px-8 max-w-[1200px] mx-auto text-black font-poppins space-y-6">
    <h2 class="font-ubuntu font-bold text-3xl mb-4">Disclaimer</h2>
    <p>Last updated: 2026</p>
    <p>The information contained on the Service is for general information purposes only.</p>
    <p>The Company assumes no responsibility for errors or omissions in the contents of the Service.</p>
    <p>In no event shall the Company be liable for any special, direct, indirect, consequential, or incidental damages or any damages whatsoever, whether in an action of contract, negligence or other tort, arising out of or in connection with the use of the Service or the contents of the Service.</p>
    <p>The Company reserves the right to make additions, deletions, or modifications to the contents on the Service at any time without prior notice.</p>
</section>
"""

with open('disclaimer.html', 'w', encoding='utf-8') as f:
    f.write(disclaimer_hero + "\n" + disclaimer_content + "\n" + contact_footer)

print("Generated privacy-policy.html and disclaimer.html")
