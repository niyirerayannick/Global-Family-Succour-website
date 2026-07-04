from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.core.models import LegalPage, SiteSetting
from apps.donations.models import DonationMethod, DonationPageContent
from apps.engagement.models import JumpInOption
from apps.pages.models import HeroSlide, ImpactStat, Page, PageSection, Value
from apps.programs.models import Program
from apps.projects.models import Project
from apps.services.models import Service

User = get_user_model()

PRIVACY_CONTENT = """
<p>Global Family Succour Organization (GFS) is a non-profit organization dedicated to supporting and empowering families in need, especially those facing suffering. GFS aims to reflect God’s love and compassion through its programs and activities. This Privacy Policy outlines how GFS collects, uses, stores, and protects personal data.</p>

<h2>1. Our Commitment to Privacy</h2>
<p>GFS is guided by values of compassion, stewardship, unity, and love. We treat all personal information shared with us as a sacred trust, ensuring transparency and accountability in how we handle data.</p>

<h2>2. Information We Collect</h2>
<p>GFS may collect the following types of information:</p>
<ul>
<li>Personal information</li>
<li>Family information</li>
<li>Usage data, including information about interaction with our website and other platforms</li>
</ul>

<h2>3. How We Use Your Information</h2>
<p>GFS uses information to:</p>
<ul>
<li>Support our programs</li>
<li>Process donations and provide receipts</li>
<li>Communicate updates, research, publications, and information about services and programs</li>
<li>Share testimonies of transformed lives with consent</li>
<li>Improve services and enhance programs in alignment with our mission</li>
<li>Comply with legal and regulatory requirements</li>
</ul>

<h2>4. Sharing of Information</h2>
<p>GFS does not sell, trade, or rent personal information. Information may be shared with trusted service providers who assist in operations and are bound by confidentiality, when required by law, or in organization-related contexts with consent.</p>

<h2>5. Data Security</h2>
<p>GFS implements standard measures to protect personal data from unauthorized access, alteration, disclosure, or destruction.</p>

<h2>6. Your Rights</h2>
<p>Users have the right to:</p>
<ul>
<li>Access personal data held by GFS</li>
<li>Request corrections to inaccurate or incomplete data</li>
<li>Withdraw consent for communications or data use</li>
<li>Request deletion of personal data, subject to legal obligations</li>
</ul>

<h2>7. Children’s Privacy</h2>
<p>GFS services are family-oriented. GFS prioritizes safeguarding children and collects data about minors only with parental or guardian consent.</p>

<h2>8. Use of Cookies</h2>
<p>The website may use cookies to enhance user experience. Users can disable cookies through browser settings.</p>

<h2>9. Changes to This Privacy Policy</h2>
<p>GFS reserves the right to update this Privacy Policy. Changes will be communicated through the website or email.</p>

<h2>10. Contact Us</h2>
<p>Email: <a href="mailto:info@globalfamilysuccour.org">info@globalfamilysuccour.org</a><br>
Phone: +250795465661<br>
Address: Rwanda</p>
"""

TERMS_CONTENT = """
<p>Welcome to Global Family Succour Organization (GFS). GFS is a Christian, non-profit organization dedicated to supporting and empowering families in need. GFS serves in alignment with biblical values of compassion, integrity, and stewardship. By accessing GFS services, website, or participating in programs, users agree to the following Terms and Conditions.</p>

<h2>1. Acceptance of Terms</h2>
<p>By engaging with GFS services, making donations, or visiting the website, users confirm that they accept and will comply with these Terms and Conditions.</p>

<h2>2. Purpose and Mission</h2>
<p>GFS exists to serve families in need, particularly those experiencing suffering, through holistic care.</p>

<h2>3. Use of Services</h2>
<p><strong>Eligibility:</strong> Programs are open to individuals and families aligned with the GFS mission to provide care, support, and advocacy for those in need.</p>
<p><strong>Prohibited Activities:</strong> Users agree not to misuse GFS services, website, or resources for fraudulent, unlawful, or malicious purposes.</p>

<h2>4. Donations</h2>
<p>Donations to GFS are voluntary and are used exclusively to support programs. All donations are non-refundable. Financial transactions are securely processed through trusted third-party payment systems.</p>

<h2>5. Intellectual Property</h2>
<p>All content, including text, images, logos, and materials on the website, are the intellectual property of GFS and protected under applicable copyright laws. Users may not reproduce, distribute, or modify content without prior written permission.</p>

<h2>6. Confidentiality and Privacy</h2>
<p>GFS is committed to safeguarding personal information in accordance with the Privacy Policy. GFS will not sell, share, or misuse data and will use it solely to fulfill its mission.</p>

<h2>7. Community Engagement</h2>
<p>GFS is a Christian-centered organization and encourages respectful behavior in line with biblical principles during interactions with the team, volunteers, and beneficiaries. Harassment, discrimination, or abuse of any kind is strictly prohibited.</p>

<h2>8. Liability</h2>
<p>GFS operates on a non-profit basis and provides services as a ministry to families in need. While GFS strives to ensure accuracy of information and programs, GFS is not liable for errors, omissions, or damages arising from participation in programs or use of services.</p>

<h2>9. Third-Party Links</h2>
<p>The website may include links to third-party websites. GFS is not responsible for the content or practices of these websites.</p>

<h2>10. Program Changes and Updates</h2>
<p>GFS reserves the right to modify, suspend, or discontinue programs or services at any time.</p>

<h2>11. Termination of Access</h2>
<p>GFS reserves the right to terminate or restrict access for users who violate these Terms and Conditions or engage in inappropriate behavior.</p>

<h2>12. Governing Law</h2>
<p>These Terms and Conditions are governed by the laws of the Republic of Rwanda.</p>

<h2>13. Contact Us</h2>
<p>Email: <a href="mailto:info@globalfamilysuccour.org">info@globalfamilysuccour.org</a><br>
Phone: +250784816879<br>
Address: Rwanda</p>
"""


class Command(BaseCommand):
    help = 'Seed Global Family Succour Organization website content'

    def handle(self, *args, **options):
        self.stdout.write('Seeding GFS content...')
        self.seed_site_settings()
        self.seed_hero()
        self.seed_values()
        self.seed_impact_stats()
        self.seed_about_page()
        self.seed_services()
        self.seed_programs()
        self.seed_projects()
        self.seed_legal_pages()
        self.seed_donation_content()
        self.seed_jump_in()
        self.seed_admin_user()
        self.stdout.write(self.style.SUCCESS('GFS content seeded successfully.'))

    def seed_site_settings(self):
        settings = SiteSetting.load()
        settings.organization_name = 'Global Family Succour Organization'
        settings.short_name = 'GFS'
        settings.organization_type = 'Christian Non-Profit Organization'
        settings.tagline = 'Restoring Families. Empowering Youth. Building Strong Communities.'
        settings.email = 'info@globalfamilysuccour.org'
        settings.phone = '+250784816879'
        settings.alternative_phone = '+250795465661'
        settings.address = 'Rwanda'
        settings.footer_description = (
            'Global Family Succour Organization (GFS) is a Christian, non-profit organization '
            'dedicated to supporting and empowering families in need.'
        )
        settings.who_we_are = (
            '<p>Global Family Succour Organization (GFS) is a Christian, non-profit organization '
            'dedicated to supporting and empowering families in need, especially those facing suffering. '
            'Rooted in biblical principles, GFS reflects God’s love and compassion through programs and '
            'activities that restore families, empower youth, and build strong communities.</p>'
        )
        settings.vision = (
            'Leading global transformation by empowering families to overcome challenges and unlock their potential.'
        )
        settings.mission = (
            'Uplifting families through holistic care, empowering them to overcome challenges and thrive.'
        )
        settings.default_meta_title = 'Global Family Succour Organization'
        settings.default_meta_description = settings.tagline
        settings.save()
        self.stdout.write('  Site settings')

    def seed_hero(self):
        HeroSlide.objects.update_or_create(
            title='Restoring Families. Empowering Youth. Building Strong Communities.',
            defaults={
                'subtitle': (
                    'Global Family Succour Organization supports and empowers families in need '
                    'through holistic care, counseling, social assistance, and community development.'
                ),
                'button_text': 'Need Help',
                'button_url': '/need-help/',
                'secondary_button_text': 'Donate',
                'secondary_button_url': '/donate/',
                'tertiary_button_text': 'Join Us',
                'tertiary_button_url': '/jump-in/',
                'order': 0,
                'is_published': True,
                'published_at': timezone.now(),
            },
        )
        self.stdout.write('  Hero slide')

    def seed_values(self):
        values = [
            ('Compassion', 'We respond to suffering with empathy and care.'),
            ('Accountability', 'We act responsibly and transparently in all we do.'),
            ('Integrity', 'We uphold honesty and moral principles.'),
            ('Unity', 'We work together to strengthen families and communities.'),
            ('Stewardship', 'We manage resources wisely for lasting impact.'),
            ('Love', 'We reflect God’s love in every interaction.'),
        ]
        for i, (title, desc) in enumerate(values):
            Value.objects.update_or_create(
                title=title,
                defaults={'description': desc, 'order': i, 'is_published': True},
            )
        self.stdout.write('  Values')

    def seed_impact_stats(self):
        stats = [
            ('Families Supported', 0, '+', 'heart'),
            ('Youth Empowered', 0, '+', 'users'),
            ('Counseling Sessions', 0, '+', 'chat'),
            ('Community Projects', 0, '+', 'home'),
            ('Partners', 0, '+', 'handshake'),
            ('Volunteers', 0, '+', 'star'),
        ]
        for i, (label, number, suffix, icon) in enumerate(stats):
            ImpactStat.objects.update_or_create(
                label=label,
                defaults={
                    'number': number,
                    'suffix': suffix,
                    'icon': icon,
                    'order': i,
                    'is_published': True,
                },
            )
        self.stdout.write('  Impact stats')

    def seed_about_page(self):
        page, _ = Page.objects.update_or_create(
            slug='about',
            defaults={
                'title': 'About Global Family Succour Organization',
                'intro': (
                    'Global Family Succour Organization (GFS) is a Christian, non-profit organization '
                    'dedicated to supporting and empowering families in need, especially those facing suffering. '
                    'Rooted in biblical principles, GFS aims to reflect God’s love and compassion through programs '
                    'and activities that restore hope, strengthen families, and empower communities.'
                ),
                'content': (
                    '<p>Global Family Succour Organization (GFS) is a Christian, non-profit organization '
                    'dedicated to supporting and empowering families in need, especially those facing suffering. '
                    'Rooted in biblical principles, GFS aims to reflect God’s love and compassion through programs '
                    'and activities that restore hope, strengthen families, and empower communities.</p>'
                ),
                'template_type': Page.TemplateType.ABOUT,
                'is_published': True,
                'meta_title': 'About Us | Global Family Succour Organization',
                'meta_description': 'Learn about GFS vision, mission, values, and faith-based approach.',
            },
        )
        sections = [
            ('Who We Are', (
                'Global Family Succour Organization (GFS) is a Christian, non-profit organization dedicated '
                'to supporting and empowering families in need, especially those facing suffering.'
            )),
            ('Our Vision', (
                'Leading global transformation by empowering families to overcome challenges and unlock their potential.'
            )),
            ('Our Mission', (
                'Uplifting families through holistic care, empowering them to overcome challenges and thrive.'
            )),
            ('Our Values', (
                'Compassion, Accountability, Integrity, Unity, Stewardship, and Love guide everything we do.'
            )),
            ('Our Faith-Based Approach', (
                'Rooted in biblical principles, GFS reflects God’s love and compassion through programs and '
                'activities that restore families, empower youth, and build strong communities.'
            )),
            ('Our Commitment to Families', (
                'We are committed to holistic care that strengthens homes, heals relationships, and empowers '
                'every family member to thrive with dignity and hope.'
            )),
        ]
        for i, (title, content) in enumerate(sections):
            PageSection.objects.update_or_create(
                page=page,
                title=title,
                defaults={
                    'content': f'<p>{content}</p>',
                    'order': i,
                    'is_published': True,
                },
            )
        self.stdout.write('  About page')

    def seed_services(self):
        services = [
            {
                'title': 'Premarital Counseling',
                'slug': 'premarital-counseling',
                'subtitle': 'Build a Strong Foundation for a Lifetime Together',
                'short_description': 'Prepare for love, purpose, and commitment with confidence and clarity.',
                'description': (
                    '<p>We equip couples with practical skills to build strong, unified, and lasting relationships. '
                    'This service helps couples prepare for marriage with understanding, communication, commitment, '
                    'and shared purpose.</p>'
                ),
                'call_to_action': 'Start your journey the right way',
                'order': 0,
            },
            {
                'title': 'Youth Counseling',
                'slug': 'youth-counseling',
                'subtitle': 'Empowering the Next Generation',
                'short_description': (
                    'We support young people to overcome challenges, discover their identity, '
                    'and build a confident, purpose-driven future.'
                ),
                'description': (
                    '<p>Youth Counseling provides emotional, personal, and spiritual support to young people '
                    'as they navigate life challenges, identity, relationships, purpose, and personal growth.</p>'
                ),
                'call_to_action': 'Unlock your potential today',
                'order': 1,
            },
            {
                'title': 'Marriage Therapy',
                'slug': 'marriage-therapy',
                'subtitle': 'Restore Love. Rebuild Trust. Renew Connection.',
                'short_description': (
                    'We help couples heal emotional wounds, strengthen their bond, and rediscover lasting harmony.'
                ),
                'description': (
                    '<p>Marriage Therapy supports couples in resolving conflicts, rebuilding trust, improving '
                    'communication, and renewing emotional connection in their relationship.</p>'
                ),
                'call_to_action': 'Reignite your relationship',
                'order': 2,
            },
            {
                'title': 'Parenting Guidance',
                'slug': 'parenting-guidance',
                'subtitle': 'Raising Strong Families Starts at Home',
                'short_description': (
                    'We guide parents to nurture confident, secure, and thriving children in a loving '
                    'and supportive environment.'
                ),
                'description': (
                    '<p>Parenting Guidance helps parents create safe, loving, and supportive homes where children '
                    'can grow with confidence, emotional security, and strong family values. A healthy society '
                    'begins with a healthy home.</p>'
                ),
                'call_to_action': 'Build a stronger family today',
                'order': 3,
            },
            {
                'title': 'Family Mediation',
                'slug': 'family-mediation',
                'subtitle': 'Turning Conflict into Understanding',
                'short_description': (
                    'We help families resolve disputes with dignity, restore trust, and move forward in peace.'
                ),
                'description': (
                    '<p>Family Mediation provides a respectful and structured process for families to resolve '
                    'conflict, rebuild communication, restore trust, and move forward peacefully.</p>'
                ),
                'call_to_action': 'Find peaceful solutions',
                'order': 4,
            },
        ]
        for data in services:
            data['is_published'] = True
            Service.objects.update_or_create(slug=data['slug'], defaults=data)
        self.stdout.write('  Services')

    def seed_programs(self):
        programs = [
            {
                'title': 'Mental Health and Psychosocial Support (MHPSS) Program',
                'slug': 'mhpss-program',
                'short_description': (
                    'Providing counseling, therapy, mediation, and emotional well-being support '
                    'to individuals, couples, youth, and families.'
                ),
                'description': (
                    '<p>The Mental Health and Psychosocial Support Program provides a comprehensive range of '
                    'support services, including Premarital Counseling, Family Therapy, Family Mediation, '
                    'Youth Counseling, and Parenting Guidance. The program strengthens individuals, improves '
                    'communication, and promotes emotional well-being.</p>'
                    '<p>It also addresses intergenerational trauma, mends fractured relationships, and fosters '
                    'the secure attachment essential for lasting family cohesion and stronger communities. '
                    'Through structured healing and reconciliation processes, GFS helps families resolve conflict, '
                    'restore emotional balance, and rebuild trust.</p>'
                ),
                'order': 0,
            },
            {
                'title': 'Emergency Social Assistance (ESA) Program',
                'slug': 'esa-program',
                'short_description': (
                    'Rapid and compassionate support for individuals and families facing immediate hardship.'
                ),
                'description': (
                    '<p>The Emergency Social Assistance Program provides rapid and compassionate support to '
                    'individuals and families facing immediate hardship. This program offers short-term relief, '
                    'emotional stabilization, and linkage to essential services for those experiencing crises '
                    'such as sudden loss, domestic violence, homelessness, or urgent psychosocial distress.</p>'
                ),
                'order': 1,
            },
            {
                'title': 'Asset-Based Community Development (ABCD) Program',
                'slug': 'abcd-program',
                'short_description': (
                    'Mobilizing existing community strengths, skills, and resources for sustainable transformation.'
                ),
                'description': (
                    '<p>The Asset-Based Community Development Program focuses on identifying and mobilizing the '
                    'existing strengths, skills, and resources within a community to drive sustainable local '
                    'transformation. Rather than emphasizing problems or deficits, ABCD empowers community members '
                    'to use what they already have to build resilience, promote collaboration, and strengthen '
                    'long-term development.</p>'
                ),
                'order': 2,
            },
        ]
        for data in programs:
            data['is_published'] = True
            Program.objects.update_or_create(slug=data['slug'], defaults=data)
        self.stdout.write('  Programs')

    def seed_projects(self):
        projects = [
            {
                'title': "Inzozi z’Ejo Project",
                'slug': 'inzozi-zejo-project',
                'short_description': (
                    'A GFS project focused on building hope and future opportunities for families and youth.'
                ),
                'description': (
                    '<p>Inzozi z’Ejo (Dreams of Tomorrow) builds hope and future opportunities for families and youth '
                    'through empowerment, mentorship, and community support.</p>'
                ),
                'status': Project.Status.ACTIVE,
                'is_featured': True,
                'order': 0,
            },
            {
                'title': 'Umuzi Project',
                'slug': 'umuzi-project',
                'short_description': (
                    'A family and community-centered project supporting stronger homes and community well-being.'
                ),
                'description': (
                    '<p>Umuzi Project supports stronger homes and community well-being through family-centered '
                    'initiatives and local engagement.</p>'
                ),
                'status': Project.Status.ACTIVE,
                'is_featured': True,
                'order': 1,
            },
            {
                'title': 'Family Podcast',
                'slug': 'family-podcast',
                'short_description': (
                    'A media and education initiative sharing family-centered conversations, guidance, '
                    'stories, and practical lessons.'
                ),
                'description': (
                    '<p>The Family Podcast shares family-centered conversations, guidance, stories, and practical '
                    'lessons to inspire and equip listeners.</p>'
                ),
                'status': Project.Status.ACTIVE,
                'is_featured': True,
                'order': 2,
            },
            {
                'title': 'Gira Umusanzu Project',
                'slug': 'gira-umusanzu-project',
                'short_description': (
                    'A community participation project encouraging people to contribute to family empowerment '
                    'and social transformation.'
                ),
                'description': (
                    '<p>Gira Umusanzu encourages community participation and contribution toward family empowerment '
                    'and social transformation.</p>'
                ),
                'status': Project.Status.ACTIVE,
                'is_featured': True,
                'order': 3,
            },
        ]
        for data in projects:
            data['is_published'] = True
            Project.objects.update_or_create(slug=data['slug'], defaults=data)
        self.stdout.write('  Projects')

    def seed_legal_pages(self):
        LegalPage.objects.update_or_create(
            slug='privacy-policy',
            defaults={
                'title': 'Privacy Policy',
                'content': PRIVACY_CONTENT,
                'bible_verse': (
                    'Whatever you do, work at it with all your heart, as working for the Lord, '
                    'not for human masters. Colossians 3:23'
                ),
                'is_published': True,
                'meta_title': 'Privacy Policy | GFS',
                'meta_description': 'How Global Family Succour Organization collects, uses, and protects personal data.',
            },
        )
        LegalPage.objects.update_or_create(
            slug='terms-and-conditions',
            defaults={
                'title': 'Terms and Conditions',
                'content': TERMS_CONTENT,
                'bible_verse': 'Let all that you do be done in love. 1 Corinthians 16:14',
                'is_published': True,
                'meta_title': 'Terms and Conditions | GFS',
                'meta_description': 'Terms and conditions for using GFS services and website.',
            },
        )
        self.stdout.write('  Legal pages')

    def seed_donation_content(self):
        content = DonationPageContent.load()
        content.title = 'Donate'
        content.description = (
            '<p>GFS welcomes voluntary donations to support its programs and services for families in need. '
            'Donations are used to support counseling, emergency social assistance, youth empowerment, '
            'community development, publications, and family restoration initiatives.</p>'
        )
        content.bank_account_info = 'Bank account details will be provided here. Please contact us for current information.'
        content.mobile_money_info = 'Mobile money details will be provided here. Please contact us for current information.'
        content.save()

        methods = [
            ('Bank Transfer', DonationMethod.MethodType.BANK, 'Transfer directly to the GFS bank account.'),
            ('Mobile Money', DonationMethod.MethodType.MOBILE_MONEY, 'Send support via mobile money.'),
        ]
        for i, (title, method_type, details) in enumerate(methods):
            DonationMethod.objects.update_or_create(
                title=title,
                defaults={
                    'method_type': method_type,
                    'details': details,
                    'instructions': 'Contact GFS for account details or use the donation interest form.',
                    'order': i,
                    'is_published': True,
                },
            )
        self.stdout.write('  Donation content')

    def seed_jump_in(self):
        options = [
            ('Become a Member', 'Join the GFS family and support our mission to restore families.', 'Apply Now', '/member/'),
            ('Become a Partner', 'Partner with us to expand our impact in communities.', 'Partner With Us', '/partner/'),
            ('Become a Volunteer', 'Share your skills and time with families in need.', 'Volunteer', '/volunteer/'),
            ('Donate', 'Support counseling, emergency assistance, and community development.', 'Give Today', '/donate/'),
        ]
        for i, (title, desc, btn, url) in enumerate(options):
            JumpInOption.objects.update_or_create(
                title=title,
                defaults={
                    'description': desc,
                    'button_text': btn,
                    'button_url': url,
                    'order': i,
                    'is_published': True,
                },
            )
        self.stdout.write('  Jump In options')

    def seed_admin_user(self):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='info@globalfamilysuccour.org',
                password='admin123',
                role=User.Role.SUPER_ADMIN,
                is_staff=True,
            )
            self.stdout.write('  Admin user (admin / admin123) — change password in production!')
        else:
            self.stdout.write('  Admin user already exists')
