from django.contrib import admin
from .models import *
admin.site.site_header='Aether Forge | AFEMS Administration'
admin.site.site_title='AFEMS'
admin.site.index_title='Enterprise Management Console'
class BaseAdmin(admin.ModelAdmin):
    readonly_fields=('created_at','updated_at')
    list_per_page=30
    search_fields=('id',)
class ClientAdmin(BaseAdmin):
    list_display=('name','client_type','contact_person','email','phone','active')
    search_fields=('name','email','kra_pin','registration_no','contact_person')
    list_filter=('client_type','active','industry')
class EmployeeAdmin(BaseAdmin):
    list_display=('employee_no','first_name','last_name','job_title','department','employment_type','status')
    search_fields=('employee_no','first_name','last_name','email','national_id','kra_pin')
    list_filter=('department','employment_type','status')
class EngagementAdmin(BaseAdmin):
    list_display=('reference','title','client','service','manager','status','due_date','contract_value')
    search_fields=('reference','title','client__name'); list_filter=('status','service')
class InvoiceAdmin(BaseAdmin):
    list_display=('invoice_no','client','issue_date','due_date','currency','total','status')
    search_fields=('invoice_no','client__name'); list_filter=('status','currency','issue_date')
class AuditLogAdmin(admin.ModelAdmin):
    list_display=('created_at','actor','action','object_type','object_reference','ip_address')
    readonly_fields=('created_at','updated_at','actor','action','object_type','object_reference','ip_address','details')
    def has_add_permission(self,request): return False
    def has_change_permission(self,request,obj=None): return False
    def has_delete_permission(self,request,obj=None): return False
for model in [Department,Lead,Service,ProjectTask,Timesheet,Receipt,Expense,PayrollRun,Payslip,LeaveRequest,TaxObligation,AuditFinding,DocumentRecord,Vendor,Asset,RiskRegister,SupportTicket,SustainabilityMetric,PublicEnquiry,Approval]:
    admin.site.register(model)
admin.site.register(Employee,EmployeeAdmin); admin.site.register(Client,ClientAdmin)
admin.site.register(Engagement,EngagementAdmin); admin.site.register(Invoice,InvoiceAdmin); admin.site.register(AuditLog,AuditLogAdmin)
