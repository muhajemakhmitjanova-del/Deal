from django.shortcuts import render, get_object_or_404, redirect
from .models import Branch, Process, Deal
from django.contrib.auth import get_user_model

User = get_user_model()





def main_page(request):
    branches = Branch.objects.all()
    processes = Process.objects.all()
    deals = Deal.objects.all()

    context = {
        'branches': branches,
        'processes': processes,
        'deals': deals,
    }

    return render(request, 'index.html', context)





def branch_detail(request, pk):
    branch = get_object_or_404(Branch, pk=pk)

    return render(request, 'branch_detail.html', {
        'branch': branch
    })



def add_branch(request):
    if request.method == 'POST':
        Branch.objects.create(
            name=request.POST.get('name'),
            address=request.POST.get('address')
        )

        return redirect('main_page')

    return render(request, 'add_branch.html')


def change_branch(request, pk):
    branch = get_object_or_404(Branch, pk=pk)

    if request.method == 'POST':
        branch.name = request.POST.get('name')
        branch.address = request.POST.get('address')
        branch.save()

        return redirect('branch_detail', pk=branch.pk)

    return render(request, 'change_branch.html', {
        'branch': branch
    })



def delete_branch(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    branch.delete()

    return redirect('main_page')





def process_detail(request, pk):
    process = get_object_or_404(Process, pk=pk)

    return render(request, 'process_detail.html', {
        'process': process
    })




def add_process(request):
    branches = Branch.objects.all()

    if request.method == 'POST':
        Process.objects.create(
            name=request.POST.get('name'),
            branch_id=request.POST.get('branch')
        )

        return redirect('main_page')

    return render(request, 'add_process.html', {
        'branches': branches
    })





def change_process(request, pk):
    process = get_object_or_404(Process, pk=pk)
    branches = Branch.objects.all()

    if request.method == 'POST':
        process.name = request.POST.get('name')
        process.branch_id = request.POST.get('branch')
        process.save()

        return redirect('process_detail', pk=process.pk)

    return render(request, 'change_process.html', {
        'process': process,
        'branches': branches
    })


def delete_process(request, pk):
    process = get_object_or_404(Process, pk=pk)
    process.delete()

    return redirect('main_page')







def deal_detail(request, pk):
    deal = get_object_or_404(Deal, pk=pk)

    return render(request, 'deal_detail.html', {
        'deal': deal
    })


def add_deal(request):
    processes = Process.objects.all()
    users = User.objects.all()

    if request.method == 'POST':
        Deal.objects.create(
            title=request.POST.get('title'),
            amount=request.POST.get('amount'),
            process_id=request.POST.get('process'),
            client_id=request.POST.get('client')
        )

        return redirect('main_page')

    return render(request, 'add_deal.html', {
        'processes': processes,
        'users': users
    })


def change_deal(request, pk):
    deal = get_object_or_404(Deal, pk=pk)

    processes = Process.objects.all()
    users = User.objects.all()

    if request.method == 'POST':
        deal.title = request.POST.get('title')
        deal.amount = request.POST.get('amount')
        deal.process_id = request.POST.get('process')
        deal.client_id = request.POST.get('client')
        deal.save()

        return redirect('deal_detail', pk=deal.pk)

    return render(request, 'change_deal.html', {
        'deal': deal,
        'processes': processes,
        'users': users
    })


def delete_deal(request, pk):
    deal = get_object_or_404(Deal, pk=pk)
    deal.delete()

    return redirect('main_page')