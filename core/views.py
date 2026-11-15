from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Sum, Count
from django.utils import timezone
from .models import (Client, Employee, Lead, Engagement, Invoice, Expense, PayrollRun,
                     TaxObligation, AuditFinding, ProjectTask, PublicEnquiry, AuditLog)
from .forms import PublicEnquiryForm

@login_required
def dashboard(request):
    invoices=Invoice.objects.exclude(status='VOID')
    revenue=invoices.filter(status='PAID').aggregate(v=Sum('total'))['v'] or 0
    receivables=invoices.exclude(status='PAID').aggregate(v=Sum('total'))['v'] or 0
    expenses=Expense.objects.filter(status__in=['APPROVED','PAID']).aggregate(v=Sum('amount'))['v'] or 0
    context={
      'clients':Client.objects.filter(active=True).count(),
      'employees':Employee.objects.filter(status='ACTIVE').count(),
      'leads':Lead.objects.exclude(stage__in=['WON','LOST']).count(),
      'engagements':Engagement.objects.filter(status='ACTIVE').count(),
      'revenue':revenue,'receivables':receivables,'expenses':expenses,
      'net_cash_indicator':revenue-expenses,
      'tasks_due':ProjectTask.objects.filter(completed=False,due_date__lte=timezone.localdate()).count(),
      'tax_due':TaxObligation.objects.filter(status__in=['UPCOMING','OVERDUE'],due_date__lte=timezone.localdate()).count(),
      'audit_findings':AuditFinding.objects.filter(closed=False).count(),
      'pending_payroll':PayrollRun.objects.filter(status__in=['DRAFT','REVIEW']).count(),
      'recent_enquiries':PublicEnquiry.objects.order_by('-created_at')[:5],
      'recent_invoices':invoices.order_by('-created_at')[:5],
    }
    return render(request,'core/dashboard.html',context)

def public_enquiry(request):
    if request.method=='POST':
        form=PublicEnquiryForm(request.POST)
        if form.is_valid():
            enquiry=form.save()
            AuditLog.objects.create(actor=request.user if request.user.is_authenticated else None,action='PUBLIC_ENQUIRY_RECEIVED',object_type='PublicEnquiry',object_reference=str(enquiry.pk),ip_address=request.META.get('REMOTE_ADDR'),details={'service_line':enquiry.service_line})
            messages.success(request,'Thank you. Your enquiry has been received. A member of our team will contact you.')
            return redirect('public_enquiry')
    else: form=PublicEnquiryForm()
    return render(request,'core/enquiry.html',{'form':form})

def health(request): return JsonResponse({'status':'ok','application':'AFEMS','time':timezone.now().isoformat()})
