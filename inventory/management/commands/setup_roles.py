from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Membuat role admin & superadmin serta akun awal untuk development"

    def add_arguments(self, parser):
        parser.add_argument(
            "--admin-username",
            type=str,
            default="admin_kasir",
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

    def handle(self, *args, **options):
        admin_group, _ = Group.objects.get_or_create(name="admin")
        superadmin_group, _ = Group.objects.get_or_create(name="superadmin")

        admin_username = options["admin_username"]
        admin_password = options["admin_password"]
        super_username = options["superadmin_username"]
        super_password = options["superadmin_password"]

        # Buat / perbarui user admin (role operasional)
        admin_user, created_admin = User.objects.get_or_create(username=admin_username)
        admin_user.set_password(admin_password)
        admin_user.is_staff = False
        admin_user.is_superuser = False
        admin_user.save()
        admin_user.groups.clear()
        admin_user.groups.add(admin_group)

        # Buat / perbarui user superadmin
        super_user, created_super = User.objects.get_or_create(username=super_username)
        super_user.set_password(super_password)
        super_user.is_staff = True
        super_user.is_superuser = True
        super_user.save()
        super_user.groups.clear()
        super_user.groups.add(superadmin_group)

        self.stdout.write(
            self.style.SUCCESS(
                f"Selesai! Admin: '{admin_username}' (group: admin) | "
                f"Superadmin: '{super_username}' (group: superadmin, is_superuser=True)"
            )
        )