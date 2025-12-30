from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from service.models import Service
from enquirydetail.models import EnquiryDetail

def home(request):
    ServicesData = Service.objects.all()
    Data = {'Services': ServicesData}
  
    EnquiryDetails = EnquiryDetail.objects.all()
    enquiry = {'EnquiryDetails': EnquiryDetails}
    return render(request, 'home.html', enquiry | Data)
def contact(request):
   
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        website = request.POST.get('website')
        message = request.POST.get('message')
        image = request.FILES.get('image')
        enquiry = EnquiryDetail(
            name=name,
            email=email,
            phone=phone,
            website=website,
            message=message,
            image=image
        )
        enquiry.save()
        # Here you can save the data to the database or send an email
   
    return render(request, 'contact.html')


def calculator(request):
    result = None
    n1 = request.GET.get('n1')
    n2 = request.GET.get('n2')

    # only attempt calculation when user provided at least one value
    if n1 is not None or n2 is not None:
        try:
            result = float(n1 or 0) + float(n2 or 0)
            url = "/home/?n1={n1}&n2={n2}&output={result}".format(n1=n1, n2=n2, result=result)
            return HttpResponseRedirect(url)
        except (ValueError, TypeError):
            result = 'Invalid input'

    return render(request, 'calculator.html', {'result': result, 'n1': n1, 'n2': n2})