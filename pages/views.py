from django.shortcuts import render, redirect
from django.http import HttpResponse


# Create your views here.
def home_page_view(request):
    html = """
    <h1>Hello!</h1>
    <a href="/requests">See your http requests</a>
    """
    return HttpResponse(html)


requests = []


def requests_page_view(request):
    global requests

    formatted_request = f"{request.method} {request.path} {dict(request.GET)}"

    if request.GET.get("resetbtn"):
        requests = [formatted_request]
        return redirect("/requests")

    requests.append(formatted_request)
    context = {"requests": requests}
    return render(request, "pages/requests.html", context)
