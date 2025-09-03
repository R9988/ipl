from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse("""
        <html>
        <body>
            <marquee behavior="scroll" direction="left" scrollamount="15">
                        <h1> PAT CUMMINS IS THE CAPTAIN OF SRH</h1>
                <img src="https://th.bing.com/th?q=Pat+Cummins+SRH+Jersey&w=120&h=120&c=1&rs=1&qlt=70&r=0&o=7&cb=1&dpr=1.5&pid=InlineBlock&rm=3&mkt=en-IN&cc=IN&setlang=en&adlt=moderate&t=1&mw=247" 
                     width="400" height="400">
                        
            </marquee>
        </body>
        </html>
                        """)