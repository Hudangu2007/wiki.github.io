from django.shortcuts import render
from django.urls import reverse
from django.shortcuts import redirect
from django.http import HttpResponseRedirect
from django import forms
from . import util
import random

class SearchForm(forms.Form): #chỉ để chứa dữ liệu
    query = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Search...',
            'class': 'form-control'
        })
    )
class CreateForm(forms.Form):
    markdown = forms.CharField()
def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })
def entries(request,entry):
    link = util.get_entry(entry)
    if link is None:
        return render(request, "encyclopedia/error.html",{
            "message": f"Entry '{entry}' not found"
        })
    return render(request, "encyclopedia/entry.html", {
        "entry": entry,
        "link": link
    })
def search(request): #request là http request kiểu POST,GET,...
    if request.method == "GET": #Mình đang để ở layout action là get nên dùng get
        query = request.GET.get('query', '').strip() #request.get là 1 quyển dictionary chứa full data; .get('query','') là lấy value từ query(query từ form ở trên) ra, nếu ko có return ''. strip để loại bỏ whitespace giữa điểm đầu và cuối
        if not query: #not query tức là query là empty string,None or whitespace --> handle cases users submit empty
            return redirect('encyclopedia:index')
        all_entries = util.list_entries()
        for entry in all_entries:
            if entry.lower() == query.lower():
                return HttpResponseRedirect(reverse('encyclopedia:entry', args = [entry]))
                # - reverse() generates URL from URL pattern name
                # - 'encyclopedia:entry' refers to the entry URL pattern
                # - args=[entry] passes the entry name as URL parameter
        search_query = [] #tạo list để thêm các substring có
        query_lower = query.lower()
        for entry in all_entries:
            entry_lower = entry.lower()
            if query_lower in entry_lower:
                search_query.append(entry)
        return render(request, "encyclopedia/search.html",{
            "contents":search_query
        })
def create(request):
    if request.method == "POST":
        title1 = request.POST.get('title1','').strip()
        markdown = request.POST.get('markdown','').strip()
        if not markdown:
            return redirect('encyclopedia:create')
        if not title1:
            return redirect('encyclopedia:create')
        all_entries = util.list_entries()
        for entry in all_entries:
            if title1.lower() == entry.lower():
                return render(request, "encyclopedia/error.html",{
                    "message": f"Encyclopedia '{title1}' already exist"
                })
        util.save_entry(title1,markdown)
        return HttpResponseRedirect(reverse('encyclopedia:entry', args = [title1]))
    return render(request, "encyclopedia/create.html")

def random_page(request): #đặt tên function khác với phần random import vào để tránh random.choice bị hiểu nhầm là lấy choice trong function
    entries = util.list_entries()
    if entries:
        random_entry = random.choice(entries)
        return HttpResponseRedirect(reverse('encyclopedia:entry', args=[random_entry]))



             
    
                                         



            
            
