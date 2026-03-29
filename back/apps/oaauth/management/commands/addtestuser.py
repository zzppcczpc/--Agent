from django.core.management.base import BaseCommand
from apps.oaauth.models import OAUser, OADepartment, UserStatusChoices


class Command(BaseCommand):
    help = '快速添加测试员工（已激活状态）'

    def add_arguments(self, parser):
        parser.add_argument('realname', type=str, help='员工姓名')
        parser.add_argument('email', type=str, help='员工邮箱')
        parser.add_argument('--password', type=str, default='111111', help='密码（默认：111111）')
        parser.add_argument('--department', type=str, default='产品开发部', help='部门名称（默认：产品开发部）')

    def handle(self, *args, **options):
        realname = options['realname']
        email = options['email']
        password = options['password']
        department_name = options['department']

        # 检查邮箱是否已存在
        if OAUser.objects.filter(email=email).exists():
            self.stdout.write(self.style.ERROR(f'邮箱 {email} 已存在！'))
            return

        # 获取部门
        try:
            department = OADepartment.objects.get(name=department_name)
        except OADepartment.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'部门 {department_name} 不存在！'))
            self.stdout.write('可用部门：')
            for dept in OADepartment.objects.all():
                self.stdout.write(f'  - {dept.name}')
            return

        # 创建用户（已激活状态）
        user = OAUser.objects.create_user(
            email=email,
            realname=realname,
            password=password
        )
        user.department = department
        user.status = UserStatusChoices.ACTIVED
        user.save()

        self.stdout.write(self.style.SUCCESS(f'✓ 成功创建员工：'))
        self.stdout.write(f'  姓名：{realname}')
        self.stdout.write(f'  邮箱：{email}')
        self.stdout.write(f'  密码：{password}')
        self.stdout.write(f'  部门：{department.name}')
        self.stdout.write(f'  状态：已激活')
