from django.core.management.base import BaseCommand
from core.models import Department, Service

class Command(BaseCommand):
    help = 'Create Aether Forge starter departments and service lines (safe to rerun).'
    def handle(self, *args, **options):
        departments = [
            'Management', 'Audit & Assurance', 'Tax & Regulatory Compliance',
            'Finance & Bookkeeping', 'Strategic Business Advisory',
            'Climate & Sustainability', 'Project Management',
            'Data Analytics & Business Intelligence', 'Legal', 'Marketing & Media',
            'Human Resources', 'Finance & Administration'
        ]
        services = [
            ('Strategic Business Advisory','Business strategy, financial intelligence, operating models and growth advisory.'),
            ('Audit & Assurance','Internal audit, external assurance support, risk assessment, internal controls and governance advisory.'),
            ('Tax & Tax Compliance Consulting','Corporate income tax, VAT, PAYE, withholding tax, tax health checks and KRA audit support.'),
            ('Finance & Bookkeeping','Bookkeeping, payroll processing, reconciliations, cash management and financial reporting.'),
            ('Climate Change Resilience & Sustainability','Climate risk assessment, adaptive capacity, sustainability strategy and environmental analytics.'),
            ('Project Management','Project planning, delivery, stakeholder coordination and process improvement.'),
            ('Data Analytics & Business Intelligence','Statistical modelling, machine learning, Power BI, SQL, visualisation and process analytics.'),
        ]
        for name in departments:
            Department.objects.get_or_create(name=name)
        for name, description in services:
            Service.objects.get_or_create(name=name, defaults={'description':description})
        self.stdout.write(self.style.SUCCESS('Aether Forge departments and seven service lines are ready.'))
