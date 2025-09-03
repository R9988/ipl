from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse("""
        <html>
        <body>
            <marquee behavior="scroll" direction="left" scrollamount="15">
                        <h1> KING KOHLI IS THE CAPTAIN OF RCB</h1>
                <img src="https://wallpaperaccess.com/full/5252567.jpg" 
                     width="300" height="300">
                        <img src="https://th.bing.com/th/id/OIP.x1yuro-owTSoevlfhGuxhQHaHa?w=153&h=180&c=7&r=0&o=7&dpr=1.5&pid=1.7&rm=3" 
                     width="300" height="300">
            </marquee>
        </body>
        </html>
    """)