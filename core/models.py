from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class TimeStamped(models.Model):
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: abstract=True

class Department(TimeStamped):
    name=models.CharField(max_length=120, unique=True)
    description=models.TextField(blank=True)
    class Meta: ordering=['name']
    def __str__(self): return self.name

class Employee(TimeStamped):
    EMPLOYMENT=[('PERM','Permanent'),('CONTRACT','Contract'),('PART','Part-time'),('CONSULT','Consultant'),('INTERN','Intern')]
    STATUS=[('ACTIVE','Active'),('LEAVE','On leave'),('EXITED','Exited')]
    user=models.OneToOneField(User,null=True,blank=True,on_delete=models.SET_NULL)
    employee_no=models.CharField(max_length=30,unique=True)
    first_name=models.CharField(max_length=80); last_name=models.CharField(max_length=80)
    email=models.EmailField(unique=True); phone=models.CharField(max_length=30,blank=True)
    national_id=models.CharField(max_length=40,blank=True); kra_pin=models.CharField(max_length=30,blank=True)
    department=models.ForeignKey(Department,null=True,blank=True,on_delete=models.SET_NULL)
    job_title=models.CharField(max_length=120); employment_type=models.CharField(max_length=10,choices=EMPLOYMENT,default='PERM')
    date_joined=models.DateField(); date_left=models.DateField(null=True,blank=True)
    basic_salary=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    bank_name=models.CharField(max_length=100,blank=True); bank_account_last4=models.CharField(max_length=4,blank=True)
    next_of_kin=models.CharField(max_length=160,blank=True); next_of_kin_phone=models.CharField(max_length=30,blank=True)
    status=models.CharField(max_length=10,choices=STATUS,default='ACTIVE')
    def __str__(self): return f'{self.employee_no} - {self.first_name} {self.last_name}'

class Client(TimeStamped):
    TYPES=[('SME','SME'),('NGO','NGO'),('CORP','Corporate'),('IND','Individual'),('PUBLIC','Public sector')]
    name=models.CharField(max_length=200); client_type=models.CharField(max_length=10,choices=TYPES,default='SME')
    registration_no=models.CharField(max_length=80,blank=True); kra_pin=models.CharField(max_length=30,blank=True)
    industry=models.CharField(max_length=120,blank=True); contact_person=models.CharField(max_length=160,blank=True)
    email=models.EmailField(blank=True); phone=models.CharField(max_length=30,blank=True)
    address=models.TextField(blank=True); assigned_to=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    consent_recorded=models.BooleanField(default=False); active=models.BooleanField(default=True)
    def __str__(self): return self.name

class Lead(TimeStamped):
    STAGES=[('NEW','New'),('CONTACTED','Contacted'),('ASSESS','Needs assessment'),('PROPOSAL','Proposal sent'),('NEGOTIATE','Negotiation'),('WON','Won'),('LOST','Lost')]
    name=models.CharField(max_length=180); organisation=models.CharField(max_length=180,blank=True)
    email=models.EmailField(); phone=models.CharField(max_length=30,blank=True)
    service_line=models.CharField(max_length=100); source=models.CharField(max_length=100,blank=True)
    estimated_value=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    stage=models.CharField(max_length=12,choices=STAGES,default='NEW'); owner=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    notes=models.TextField(blank=True)
    def __str__(self): return f'{self.name} - {self.service_line}'

class Service(TimeStamped):
    name=models.CharField(max_length=150,unique=True); description=models.TextField(blank=True)
    active=models.BooleanField(default=True); standard_rate=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    def __str__(self): return self.name

class Engagement(TimeStamped):
    STATUS=[('DRAFT','Draft'),('ACTIVE','Active'),('ON_HOLD','On hold'),('REVIEW','Under review'),('COMPLETE','Complete'),('CANCELLED','Cancelled')]
    reference=models.CharField(max_length=40,unique=True); title=models.CharField(max_length=200)
    client=models.ForeignKey(Client,on_delete=models.PROTECT); service=models.ForeignKey(Service,null=True,blank=True,on_delete=models.SET_NULL)
    manager=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    scope=models.TextField(blank=True); start_date=models.DateField(null=True,blank=True); due_date=models.DateField(null=True,blank=True)
    contract_value=models.DecimalField(max_digits=14,decimal_places=2,default=0); budget_cost=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    status=models.CharField(max_length=12,choices=STATUS,default='DRAFT')
    def __str__(self): return f'{self.reference} - {self.title}'

class ProjectTask(TimeStamped):
    engagement=models.ForeignKey(Engagement,on_delete=models.CASCADE,related_name='tasks')
    title=models.CharField(max_length=180); description=models.TextField(blank=True)
    assigned_to=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    due_date=models.DateField(null=True,blank=True); completed=models.BooleanField(default=False)
    priority=models.CharField(max_length=10,choices=[('LOW','Low'),('MED','Medium'),('HIGH','High')],default='MED')
    def __str__(self): return self.title

class Timesheet(TimeStamped):
    employee=models.ForeignKey(Employee,on_delete=models.PROTECT); engagement=models.ForeignKey(Engagement,on_delete=models.PROTECT)
    work_date=models.DateField(); hours=models.DecimalField(max_digits=5,decimal_places=2); billable=models.BooleanField(default=True)
    description=models.TextField(blank=True); approved=models.BooleanField(default=False)
    def __str__(self): return f'{self.employee} / {self.work_date} / {self.hours}h'

class Invoice(TimeStamped):
    STATUS=[('DRAFT','Draft'),('ISSUED','Issued'),('PARTIAL','Part-paid'),('PAID','Paid'),('OVERDUE','Overdue'),('VOID','Void')]
    invoice_no=models.CharField(max_length=40,unique=True); client=models.ForeignKey(Client,on_delete=models.PROTECT)
    engagement=models.ForeignKey(Engagement,null=True,blank=True,on_delete=models.SET_NULL)
    issue_date=models.DateField(default=timezone.localdate); due_date=models.DateField(null=True,blank=True)
    currency=models.CharField(max_length=3,default='KES'); subtotal=models.DecimalField(max_digits=14,decimal_places=2)
    tax_amount=models.DecimalField(max_digits=14,decimal_places=2,default=0); total=models.DecimalField(max_digits=14,decimal_places=2)
    status=models.CharField(max_length=10,choices=STATUS,default='DRAFT'); notes=models.TextField(blank=True)
    def __str__(self): return self.invoice_no

class Receipt(TimeStamped):
    invoice=models.ForeignKey(Invoice,on_delete=models.PROTECT,related_name='receipts')
    receipt_no=models.CharField(max_length=40,unique=True); received_on=models.DateField(default=timezone.localdate)
    amount=models.DecimalField(max_digits=14,decimal_places=2); method=models.CharField(max_length=30,choices=[('BANK','Bank'),('MPESA','M-Pesa'),('CASH','Cash'),('CARD','Card'),('OTHER','Other')])
    transaction_ref=models.CharField(max_length=100,blank=True)
    def __str__(self): return self.receipt_no

class Expense(TimeStamped):
    STATUS=[('SUBMITTED','Submitted'),('APPROVED','Approved'),('REJECTED','Rejected'),('PAID','Paid')]
    date=models.DateField(default=timezone.localdate); category=models.CharField(max_length=100)
    description=models.TextField(); amount=models.DecimalField(max_digits=14,decimal_places=2); currency=models.CharField(max_length=3,default='KES')
    vendor=models.CharField(max_length=160,blank=True); engagement=models.ForeignKey(Engagement,null=True,blank=True,on_delete=models.SET_NULL)
    submitted_by=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL); status=models.CharField(max_length=12,choices=STATUS,default='SUBMITTED')
    approved_by=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL,related_name='approved_expenses')
    def __str__(self): return f'{self.category} - {self.amount}'

class PayrollRun(TimeStamped):
    STATUS=[('DRAFT','Draft'),('REVIEW','In review'),('APPROVED','Approved'),('PAID','Paid')]
    period=models.CharField(max_length=7,help_text='YYYY-MM'); run_date=models.DateField(default=timezone.localdate)
    gross_total=models.DecimalField(max_digits=14,decimal_places=2,default=0); deductions_total=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    net_total=models.DecimalField(max_digits=14,decimal_places=2,default=0); status=models.CharField(max_length=10,choices=STATUS,default='DRAFT')
    prepared_by=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL)
    def __str__(self): return f'Payroll {self.period}'

class Payslip(TimeStamped):
    run=models.ForeignKey(PayrollRun,on_delete=models.CASCADE,related_name='payslips'); employee=models.ForeignKey(Employee,on_delete=models.PROTECT)
    basic=models.DecimalField(max_digits=14,decimal_places=2); allowances=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    gross=models.DecimalField(max_digits=14,decimal_places=2); paye=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    nssf=models.DecimalField(max_digits=14,decimal_places=2,default=0); shif=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    housing_levy=models.DecimalField(max_digits=14,decimal_places=2,default=0); other_deductions=models.DecimalField(max_digits=14,decimal_places=2,default=0)
    net=models.DecimalField(max_digits=14,decimal_places=2)
    def __str__(self): return f'{self.employee} - {self.run.period}'

class LeaveRequest(TimeStamped):
    employee=models.ForeignKey(Employee,on_delete=models.PROTECT); leave_type=models.CharField(max_length=40)
    start_date=models.DateField(); end_date=models.DateField(); reason=models.TextField(blank=True)
    status=models.CharField(max_length=10,choices=[('PENDING','Pending'),('APPROVED','Approved'),('REJECTED','Rejected')],default='PENDING')
    reviewed_by=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL)
    def __str__(self): return f'{self.employee} - {self.leave_type}'

class TaxObligation(TimeStamped):
    client=models.ForeignKey(Client,null=True,blank=True,on_delete=models.CASCADE)
    obligation=models.CharField(max_length=100); period=models.CharField(max_length=30,blank=True)
    due_date=models.DateField(); status=models.CharField(max_length=12,choices=[('UPCOMING','Upcoming'),('FILED','Filed'),('PAID','Paid'),('OVERDUE','Overdue')],default='UPCOMING')
    assigned_to=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    amount_due=models.DecimalField(max_digits=14,decimal_places=2,default=0); acknowledgement_ref=models.CharField(max_length=100,blank=True)
    def __str__(self): return f'{self.obligation} - {self.client or "Company"}'

class AuditFinding(TimeStamped):
    engagement=models.ForeignKey(Engagement,on_delete=models.CASCADE); finding_ref=models.CharField(max_length=40)
    title=models.CharField(max_length=200); criteria=models.TextField(blank=True); condition=models.TextField(blank=True)
    cause=models.TextField(blank=True); effect=models.TextField(blank=True); recommendation=models.TextField(blank=True)
    rating=models.CharField(max_length=10,choices=[('LOW','Low'),('MEDIUM','Medium'),('HIGH','High'),('CRITICAL','Critical')],default='MEDIUM')
    management_response=models.TextField(blank=True); action_owner=models.CharField(max_length=160,blank=True)
    target_date=models.DateField(null=True,blank=True); closed=models.BooleanField(default=False)
    def __str__(self): return f'{self.finding_ref} - {self.title}'

class DocumentRecord(TimeStamped):
    CLASS=[('INTERNAL','Internal'),('CONFIDENTIAL','Confidential'),('CLIENT','Client confidential'),('PUBLIC','Public')]
    title=models.CharField(max_length=200); client=models.ForeignKey(Client,null=True,blank=True,on_delete=models.CASCADE)
    engagement=models.ForeignKey(Engagement,null=True,blank=True,on_delete=models.CASCADE)
    classification=models.CharField(max_length=12,choices=CLASS,default='INTERNAL')
    file=models.FileField(upload_to='documents/%Y/%m/',null=True,blank=True)
    owner=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL); version=models.CharField(max_length=20,default='1.0')
    retention_until=models.DateField(null=True,blank=True); notes=models.TextField(blank=True)
    def __str__(self): return self.title

class Vendor(TimeStamped):
    name=models.CharField(max_length=180); contact_person=models.CharField(max_length=150,blank=True)
    email=models.EmailField(blank=True); phone=models.CharField(max_length=30,blank=True); kra_pin=models.CharField(max_length=30,blank=True)
    category=models.CharField(max_length=100,blank=True); active=models.BooleanField(default=True)
    def __str__(self): return self.name

class Asset(TimeStamped):
    asset_tag=models.CharField(max_length=40,unique=True); name=models.CharField(max_length=150)
    category=models.CharField(max_length=100); purchase_date=models.DateField(null=True,blank=True)
    purchase_cost=models.DecimalField(max_digits=14,decimal_places=2,default=0); assigned_to=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    location=models.CharField(max_length=120,blank=True); condition=models.CharField(max_length=80,blank=True)
    def __str__(self): return f'{self.asset_tag} - {self.name}'

class RiskRegister(TimeStamped):
    risk_id=models.CharField(max_length=40,unique=True); title=models.CharField(max_length=180); category=models.CharField(max_length=100)
    description=models.TextField(); likelihood=models.PositiveSmallIntegerField(default=3); impact=models.PositiveSmallIntegerField(default=3)
    mitigation=models.TextField(blank=True); owner=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    status=models.CharField(max_length=12,choices=[('OPEN','Open'),('MITIGATING','Mitigating'),('CLOSED','Closed')],default='OPEN')
    def __str__(self): return f'{self.risk_id} - {self.title}'

class SupportTicket(TimeStamped):
    client=models.ForeignKey(Client,null=True,blank=True,on_delete=models.SET_NULL); subject=models.CharField(max_length=180)
    description=models.TextField(); priority=models.CharField(max_length=10,choices=[('LOW','Low'),('MED','Medium'),('HIGH','High')],default='MED')
    status=models.CharField(max_length=12,choices=[('OPEN','Open'),('IN_PROGRESS','In progress'),('RESOLVED','Resolved'),('CLOSED','Closed')],default='OPEN')
    assigned_to=models.ForeignKey(Employee,null=True,blank=True,on_delete=models.SET_NULL)
    def __str__(self): return self.subject

class SustainabilityMetric(TimeStamped):
    client=models.ForeignKey(Client,null=True,blank=True,on_delete=models.SET_NULL); engagement=models.ForeignKey(Engagement,null=True,blank=True,on_delete=models.SET_NULL)
    metric_name=models.CharField(max_length=120); value=models.DecimalField(max_digits=18,decimal_places=4); unit=models.CharField(max_length=40)
    reporting_period=models.CharField(max_length=30); methodology=models.TextField(blank=True)
    def __str__(self): return f'{self.metric_name} - {self.reporting_period}'

class PublicEnquiry(TimeStamped):
    name=models.CharField(max_length=160); organisation=models.CharField(max_length=180,blank=True)
    email=models.EmailField(); phone=models.CharField(max_length=30,blank=True); service_line=models.CharField(max_length=120)
    message=models.TextField(); consent=models.BooleanField(default=False); source=models.CharField(max_length=80,default='Website')
    converted_lead=models.OneToOneField(Lead,null=True,blank=True,on_delete=models.SET_NULL)
    def __str__(self): return f'{self.name} - {self.service_line}'

class Approval(TimeStamped):
    item_type=models.CharField(max_length=80); item_reference=models.CharField(max_length=80)
    requested_by=models.ForeignKey(User,on_delete=models.PROTECT,related_name='approval_requests')
    approver=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL,related_name='approval_actions')
    status=models.CharField(max_length=12,choices=[('PENDING','Pending'),('APPROVED','Approved'),('REJECTED','Rejected')],default='PENDING')
    comments=models.TextField(blank=True); decided_at=models.DateTimeField(null=True,blank=True)
    def __str__(self): return f'{self.item_type}: {self.item_reference} ({self.status})'

class AuditLog(TimeStamped):
    actor=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL); action=models.CharField(max_length=100)
    object_type=models.CharField(max_length=100); object_reference=models.CharField(max_length=100,blank=True)
    ip_address=models.GenericIPAddressField(null=True,blank=True); details=models.JSONField(default=dict,blank=True)
    def __str__(self): return f'{self.action} - {self.object_type}'
