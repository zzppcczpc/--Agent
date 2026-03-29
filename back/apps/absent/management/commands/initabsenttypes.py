from django.core.management.base import BaseCommand
from apps.absent.models import AbsentType


class Command(BaseCommand):
    help = '初始化请假类型'

    def handle(self, *args, **options):
        # 常见的请假类型
        types = [
            '事假',
            '病假',
            '年假',
            '婚假',
            '产假',
            '陪产假',
            '丧假',
            '调休',
        ]
        
        for type_name in types:
            # 如果不存在才创建
            if not AbsentType.objects.filter(name=type_name).exists():
                AbsentType.objects.create(name=type_name)
                self.stdout.write(f'创建请假类型：{type_name}')
        
        self.stdout.write(self.style.SUCCESS('请假类型初始化完成！'))
        
        # 显示所有请假类型
        all_types = AbsentType.objects.all()
        self.stdout.write(f'\n当前共有 {all_types.count()} 种请假类型：')
        for t in all_types:
            self.stdout.write(f'  - {t.name}')
