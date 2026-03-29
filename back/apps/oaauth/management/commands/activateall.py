from django.core.management.base import BaseCommand
from apps.oaauth.models import OAUser, UserStatusChoices


class Command(BaseCommand):
    help = '激活所有用户'

    def handle(self, *args, **options):
        # 激活所有用户
        count = OAUser.objects.all().update(status=UserStatusChoices.ACTIVED)
        self.stdout.write(self.style.SUCCESS(f'成功激活 {count} 个用户！'))
        
        # 显示所有用户状态
        for user in OAUser.objects.all():
            status_text = '已激活' if user.status == UserStatusChoices.ACTIVED else '未激活'
            self.stdout.write(f'{user.realname} ({user.email}): {status_text}')
