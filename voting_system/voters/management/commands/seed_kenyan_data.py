
import random
from django.core.management.base import BaseCommand
from voters.models import Voter, Vote

class Command(BaseCommand):
    help = 'Seed the database with Kenyan voter data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--voters',
            type=int,
            default=100,
            help='Number of voters to create (default: 100)',
        )
        parser.add_argument(
            '--turnout',
            type=int,
            default=30,
            help='Percentage of voters who should vote (default: 30)',
        )
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before seeding',
        )

    # Kenyan names data
    KENYAN_FIRST_NAMES = [
        # Kikuyu names
        'Njoki', 'Wanjiku', 'Kamau', 'Mwangi', 'Njuguna', 'Wangari', 'Nduta', 'Gathoni',
        'Kiprotich', 'Wambui', 'Gachanja', 'Mureithi', 'Nyambura', 'Githinji', 'Waithera',
        
        # Luo names
        'Achieng', 'Otieno', 'Odhiambo', 'Awino', 'Anyango', 'Omondi', 'Adhiambo', 'Okoth',
        'Onyango', 'Akinyi', 'Owuor', 'Ochieng', 'Apiyo', 'Oginga', 'Akoth',
        
        # Luhya names
        'Wekesa', 'Wafula', 'Makokha', 'Mukhwana', 'Nabwire', 'Nekesa', 'Barasa', 'Wanjala',
        'Simiyu', 'Masinde', 'Namutala', 'Wanyonyi', 'Khaemba', 'Soita', 'Wanyama',
        
        # Kalenjin names
        'Kipchoge', 'Kiprono', 'Cheruiyot', 'Rotich', 'Bett', 'Kemboi', 'Lagat', 'Kiprop',
        'Chepkwony', 'Jelagat', 'Kipyegon', 'Chepkoech', 'Ruto', 'Sang', 'Korir',
        
        # Kamba names
        'Mutinda', 'Musyoka', 'Nduku', 'Kyalo', 'Mutheu', 'Wanza', 'Nzomo', 'Kioko',
        'Mulwa', 'Kavata', 'Ndinda', 'Mbua', 'Nthiwa', 'Syombua', 'Muema',
        
        # Meru names
        'Mwenda', 'Mugambi', 'Kinyua', 'Kagwiria', 'Kirimi', 'Murungi', 'Kawira', 'Njeru',
        'Gichunge', 'Kathure', 'Kigera', 'Mwiti', 'Karambu', 'Kinya', 'Githae',
        
        # Kisii names
        'Nyaboke', 'Moraa', 'Nyachieo', 'Bosire', 'Ondieki', 'Kerubo', 'Nyamweya', 'Getange',
        'Omwando', 'Mokua', 'Nyangau', 'Omambia', 'Kwamboka', 'Mayaka', 'Magak',
        
        # Common Christian names
        'James', 'Mary', 'John', 'Grace', 'Peter', 'Margaret', 'Paul', 'Jane', 'David', 'Faith',
        'Samuel', 'Ruth', 'Daniel', 'Joyce', 'Joseph', 'Anne', 'Michael', 'Susan', 'Francis', 'Rose'
    ]

    KENYAN_SURNAMES = [
        # Kikuyu surnames
        'Kinyanjui', 'Githui', 'Macharia', 'Muigai', 'Kimani', 'Gikandi', 'Mbugua', 'Karega',
        'Thuo', 'Mwangi', 'Githongo', 'Kariuki', 'Njoroge', 'Kamande', 'Waiganjo',
        
        # Luo surnames
        'Odinga', 'Oloo', 'Ogola', 'Oyugi', 'Ouma', 'Ojiambo', 'Osogo', 'Ochola',
        'Opondo', 'Owino', 'Oyier', 'Obondo', 'Okello', 'Ongeri', 'Oluoch',
        
        # Luhya surnames
        'Wetangula', 'Mudavadi', 'Shikuku', 'Wamalwa', 'Muliro', 'Khaemba', 'Wanyonyi',
        'Wekesa', 'Barasa', 'Mabonga', 'Simiyu', 'Wanjala', 'Masinde', 'Mukhwana', 'Makokha',
        
        # Kalenjin surnames
        'Kipchoge', 'Ruto', 'Moi', 'Biwott', 'Kosgey', 'Keter', 'Cheramboss', 'Kipsang',
        'Kiprotich', 'Cheruiyot', 'Rotich', 'Lagat', 'Bett', 'Kemboi', 'Korir',
        
        # Kamba surnames
        'Kalonzo', 'Mutua', 'Musyoka', 'Kilonzo', 'Mbithi', 'Ndambuki', 'Munyao', 'Nzioki',
        'Kitonga', 'Mwangangi', 'Mutinda', 'Kyalo', 'Kioko', 'Mulwa', 'Nthiwa',
        
        # Meru surnames
        'Murungi', 'Kinyua', 'Munya', 'Miriti', 'Mugambi', 'Kirimi', 'Njeru', 'Mwenda',
        'Kathuri', 'Gitonga', 'Kigera', 'Mwiti', 'Githae', 'Kinya', 'Mutwiri',
        
        # Other common surnames
        'Wanjau', 'Kiprotich', 'Chebet', 'Kiplagat', 'Muthomi', 'Githinji', 'Nyong',
        'Chege', 'Waiguru', 'Ndegwa', 'Karanja', 'Wachira', 'Gathogo', 'Kinuthia', 'Mbatha'
    ]

    # Presidential candidates from recent Kenyan elections
    KENYAN_CANDIDATES = [
        'William Ruto',
        'Raila Odinga', 
        'George Wajackoyah',
        'David Waihiga',
        'Uhuru Kenyatta',
        'Martha Karua',
        'Rigathi Gachagua',
        'Kalonzo Musyoka',
        'Musalia Mudavadi',
        'Moses Wetangula',
        'Eugine Wamalwa',
        'Peter Kenneth',
        'Abduba Dida',
        'Nazlin Umar',
        'Walter Mong\'are',
        'Mohamed Dida',
        'Japheth Kaluyu',
        'Michael Wainaina',
        'Cyrus Jirongo',
        'Ekuru Aukot'
    ]

    def generate_kenyan_username(self):
        """Generate a realistic Kenyan name combination"""
        first_name = random.choice(self.KENYAN_FIRST_NAMES)
        surname = random.choice(self.KENYAN_SURNAMES)
        return f"{first_name}_{surname}".lower()

    def seed_voters(self, num_voters):
        """Seed voters with Kenyan names"""
        self.stdout.write(f"Creating {num_voters} Kenyan voters...")
        
        voters_created = 0
        attempts = 0
        max_attempts = num_voters * 3  # Prevent infinite loop
        
        while voters_created < num_voters and attempts < max_attempts:
            attempts += 1
            username = self.generate_kenyan_username()
            
            # Check if username already exists
            if not Voter.objects.filter(username=username).exists():
                # Create voter with default password
                voter = Voter.objects.create_user(
                    username=username,
                    password='kenya2024',  # Default password for all test users
                    role='voter'
                )
                voters_created += 1
                
                if voters_created % 10 == 0:
                    self.stdout.write(f"Created {voters_created} voters...")
        
        self.stdout.write(
            self.style.SUCCESS(f"Successfully created {voters_created} voters")
        )
        return voters_created

    def seed_admin_users(self):
        """Create admin users with Kenyan names"""
        self.stdout.write("Creating admin users...")
        
        admin_usernames = [
            'wanjiku_admin',
            'kamau_system', 
            'achieng_supervisor',
            'kipchoge_manager',
            'admin_kenya'
        ]
        
        admins_created = 0
        for username in admin_usernames:
            if not Voter.objects.filter(username=username).exists():
                Voter.objects.create_superuser(
                    username=username,
                    password='cp7kvt'
                )
                admins_created += 1
                self.stdout.write(f"Created admin: {username}")
        
        self.stdout.write(
            self.style.SUCCESS(f"Created {admins_created} admin users")
        )
        return admins_created

    def seed_votes(self, percentage):
        """Create votes for a percentage of voters"""
        voters = Voter.objects.filter(role='voter', has_voted=False)
        total_voters = voters.count()
        num_to_vote = int(total_voters * percentage / 100)
        
        self.stdout.write(f"Creating votes for {num_to_vote} out of {total_voters} voters...")
        
        voters_to_vote = random.sample(list(voters), min(num_to_vote, total_voters))
        votes_created = 0
        
        for voter in voters_to_vote:
            candidate = random.choice(self.KENYAN_CANDIDATES)
            
            # Create vote
            Vote.objects.create(
                voter=voter,
                candidate=candidate
            )
            
            # Mark voter as having voted
            voter.has_voted = True
            voter.save()
            
            votes_created += 1
            
            if votes_created % 10 == 0:
                self.stdout.write(f"Created {votes_created} votes...")
        
        self.stdout.write(
            self.style.SUCCESS(f"Successfully created {votes_created} votes")
        )
        return votes_created

    def clear_existing_data(self):
        """Clear existing voter and vote data"""
        self.stdout.write("Clearing existing data...")
        Vote.objects.all().delete()
        Voter.objects.all().delete()
        self.stdout.write(self.style.SUCCESS("Existing data cleared"))

    def print_statistics(self):
        """Print database statistics"""
        total_voters = Voter.objects.count()
        total_admins = Voter.objects.filter(role='admin').count()
        total_regular_voters = Voter.objects.filter(role='voter').count()
        voters_who_voted = Voter.objects.filter(has_voted=True).count()
        total_votes = Vote.objects.count()
        
        self.stdout.write("\n" + "="*50)
        self.stdout.write("DATABASE STATISTICS")
        self.stdout.write("="*50)
        self.stdout.write(f"Total users: {total_voters}")
        self.stdout.write(f"Admin users: {total_admins}")
        self.stdout.write(f"Regular voters: {total_regular_voters}")
        self.stdout.write(f"Voters who have voted: {voters_who_voted}")
        self.stdout.write(f"Total votes cast: {total_votes}")
        
        if total_regular_voters > 0:
            turnout = (voters_who_voted / total_regular_voters) * 100
            self.stdout.write(f"Voter turnout: {turnout:.1f}%")
        
        # Show vote distribution
        if total_votes > 0:
            self.stdout.write("\nVOTE DISTRIBUTION:")
            vote_counts = {}
            for vote in Vote.objects.all():
                candidate = vote.candidate
                vote_counts[candidate] = vote_counts.get(candidate, 0) + 1
            
            sorted_candidates = sorted(vote_counts.items(), key=lambda x: x[1], reverse=True)
            for candidate, count in sorted_candidates:
                percentage = (count / total_votes) * 100
                self.stdout.write(f"{candidate}: {count} votes ({percentage:.1f}%)")
        
        self.stdout.write("="*50)

    def handle(self, *args, **options):
        """Main command handler"""
        self.stdout.write(
            self.style.SUCCESS("KENYAN VOTER DATA SEEDING STARTED")
        )
        
        # Clear existing data if requested
        if options['clear']:
            self.clear_existing_data()
        
        num_voters = options['voters']
        vote_percentage = options['turnout']
        
        self.stdout.write(f"Seeding database with {num_voters} voters and {vote_percentage}% turnout...")
        
        # Seed data
        self.seed_admin_users()
        self.seed_voters(num_voters)
        self.seed_votes(vote_percentage)
        
        # Show statistics
        self.print_statistics()
        
        self.stdout.write(
            self.style.SUCCESS("Seeding complete!")
        )
        self.stdout.write("Default passwords:")
        self.stdout.write("- Voters: 'kenya2024'")
        self.stdout.write("- Admins: 'admin2024kenya'")