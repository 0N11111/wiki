from django.shortcuts import render, redirect

from . import util

import random

import markdown2




def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

from django.shortcuts import render
from . import util
import markdown2

def entry(request, title):
    content = util.get_entry(title)

    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Page not found."
        })

    # html = markdown2.markdown(content)
    html = markdown2.markdown(content)  # raw markdown, no conversion

    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html
    })



def search(request):
    query = request.GET.get('q', '')
    entries = util.list_entries()
    matched_entries = [entry for entry in entries if query.lower() in entry.lower()]

    if query in entries:
        return entry(request, query)

    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": matched_entries
    })

def new_page(request):
    if request.method == "POST":
        title = request.POST.get("title").strip()
        content = request.POST.get("content").strip()



        entries = util.list_entries()
        for entry_name in entries:
                if entry_name.lower() == title.lower():
                    return render(request, "encyclopedia/error.html", {"error" : "An Entry with a Corresponding Title Already Exists."})

        util.save_entry(title, content)
        html = markdown2.markdown(content)    
        return render(request, "encyclopedia/entry.html",
                      {
                      "title": title, 
                      "content": html
                      
                      })        



    return render(request, "encyclopedia/new_page.html")


def edit(request, title):
    
    if request.method == "GET":
        content = util.get_entry(title)
        if content is None:
            return render(request, "encyclopedia/error.html", {
                "message": "Page not found."
            })
        return render(request, "encyclopedia/edit.html", {
            "title": title,
            "content": content
        })

    
    if request.method == "POST":
        new_content = request.POST.get("content").strip()
        util.save_entry(title, new_content)
        return redirect("entry", title=title)    



 

def random_page(request):
    entries = util.list_entries()
    random_entry = random.choice(entries)
    return redirect("entry", title=random_entry)
           