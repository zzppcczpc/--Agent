from django.core.management.base import BaseCommand
from django.db import connection
from apps.oaauth.models import OAUser, OADepartment
from apps.absent.models import Absent, AbsentType
from apps.inform.models import Inform, InformRead
from apps.staff.models import *


class Command(BaseCommand):
    help = '清除所有数据并重置自增ID'

    def add_arguments(self, parser):
        parser.add_argument(
            '--confirm',
            action='store_true',
            help='确认删除所有数据',
        )

    def handle(self, *args, **options):
        if not options['confirm']:
            self.stdout.write(self.style.WARNING('⚠️  警告：此操作将删除所有数据！'))
            self.stdout.write(self.style.WARNING('如果确认要删除，请使用: python manage.py resetdb --confirm'))
            return

        self.stdout.write(self.style.WARNING('开始清除数据...'))

        try:
            # 1. 删除所有数据（按依赖关系顺序）
            self.stdout.write('删除通知阅读记录...')
            InformRead.objects.all().delete()
            
            self.stdout.write('删除通知...')
            Inform.objects.all().delete()
            
            self.stdout.write('删除请假记录...')
            Absent.objects.all().delete()
            
            self.stdout.write('删除用户...')
            OAUser.objects.all().delete()
            
            self.stdout.write('删除部门...')
            OADepartment.objects.all().delete()
            
            self.stdout.write('删除请假类型...')
            AbsentType.objects.all().delete()

            # 2. 重置自增ID（MySQL）
            self.stdout.write('\n重置自增ID...')
            with connection.cursor() as cursor:
                # 获取数据库名
                db_name = connection.settings_dict['NAME']
                
                # 重置各表的自增ID
                tables = [
                    'oaauth_oadepartment',
                    'absent_absenttype',
                    'absent_absent',
                    'inform_inform',
                    'inform_informread',
                ]
                
                for table in tables:
                    try:
                        cursor.execute(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
                        self.stdout.write(f'  ✓ 重置 {table}')
                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f'  ⚠ {table}: {str(e)}'))

            self.stdout.write(self.style.SUCCESS('\n✓ 数据清除完成！'))
            self.stdout.write(self.style.SUCCESS('✓ 自增ID已重置！'))
            self.stdout.write('\n现在可以重新初始化数据：')
            self.stdout.write('  1. python manage.py initdepartments')
            self.stdout.write('  2. python manage.py inituser')
            self.stdout.write('  3. python manage.py initabsenttypes')

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'\n✗ 错误：{str(e)}'))
