from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Membuat role admin, superadmin, dan masteradmin serta akun awal untuk development"

    def add_arguments(self, parser):
        parser.add_argument(
            "--admin-username",
            type=str,
            default="admin",
            help="Username akun role admin",
        )
        parser.add_argument(
            "--admin-password",
            type=str,
            default="admin12345",
            help="Password akun role admin",
        )
        parser.add_argument(
            "--superadmin-username",
            type=str,
            default="superadmin",
            help="Username akun role superadmin",
        )
        parser.add_argument(
            "--superadmin-password",
            type=str,
            default="superadmin12345",
            help="Password akun role superadmin",
        )
        parser.add_argument(
            "--masteradmin-username",
            type=str,
            default="masteradmin",
            help="Username akun role masteradmin",
        )
        parser.add_argument(
            "--masteradmin-password",
            type=str,
            default="masteradmin12345",
            help="Password akun role masteradmin",
        )

    def handle(self, *args, **options):
        admin_group, _ = Group.objects.get_or_create(name="admin")
        superadmin_group, _ = Group.objects.get_or_create(name="superadmin")
        masteradmin_group, _ = Group.objects.get_or_create(name="masteradmin")

        admin_username = options["admin_username"]
        admin_password = options["admin_password"]
        super_username = options["superadmin_username"]
        super_password = options["superadmin_password"]
        master_username = options["masteradmin_username"]
        master_password = options["masteradmin_password"]

        # 1. Akun admin (operasional)
        admin_user, _ = User.objects.get_or_create(username=admin_username)
        admin_user.set_password(admin_password)
        admin_user.is_staff = False
        admin_user.is_superuser = False
        admin_user.save()
        admin_user.groups.clear()
        admin_user.groups.add(admin_group)

        # 2. Akun superadmin (keuangan & laporan)
        super_user, _ = User.objects.get_or_create(username=super_username)
        super_user.set_password(super_password)
        super_user.is_staff = False
        super_user.is_superuser = False
        super_user.save()
        super_user.groups.clear()
        super_user.groups.add(superadmin_group)

        # 3. Akun masteradmin (akses penuh + fitur master)
        master_user, _ = User.objects.get_or_create(username=master_username)
        master_user.set_password(master_password)
        master_user.is_staff = True
        master_user.is_superuser = True
        master_user.save()
        master_user.groups.clear()
        master_user.groups.add(masteradmin_group)

        self.stdout.write(
            self.style.SUCCESS(
                f"Selesai! Admin: '{admin_username}' | "
                f"Superadmin: '{super_username}' | "
                f"Masteradmin: '{master_username}'"
            )
        )