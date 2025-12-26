from django.shortcuts import render
from app.forms import *
from django.http import HttpResponse
# Create your views here.
from django.views.generic import TemplateView,FormView

class RenderByhtmlpage(TemplateView):
    template_name='RenderByhtmlpage.html'
    def get_context_data(self, **kwargs):
        ECDO=super().get_context_data(**kwargs)
        ECDO['name']='ramya'
        ECDO['age']=21
        return ECDO
class InsertByTV(TemplateView):
    template_name='InsertByTV.html'
    def get_context_data(self, **kwargs):
        ECDO=super().get_context_data(**kwargs)
        ECDO['ESMFO']=StudentMF()
        return ECDO
    def post(self,request):
        SMFDO=StudentMF(request.POST)
        if SMFDO.is_valid():
            SMFDO.save()
            return HttpResponse('it  is created')

class InsertByFV(FormView):
    template_name='InsertByFV.html'
    form_class=StudentMF 
    def form_valid(self, form):
        form.save()
        return HttpResponse('It is created')



