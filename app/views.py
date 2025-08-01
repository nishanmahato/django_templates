from django.shortcuts import render

class Demo:
    def __init__(self):
        self.value = "deault value"

def home(request):
    
    # var1 = "This is from var1"
    # username = "Ram@123"
    user = {'name': "ram", 'age': 25}
    interest =["coding","reading","writing"]
    demo_obj = Demo()

    context = {
        # 'var1': var1,
        # 'username': username
        'user': user,
        'user_interest': interest,
        'demo_obj': demo_obj
    }
    return render (request, "app/home.html", context)


def Posts(request):

    user_role = "user"

    posts_data = [
        {
            'title': "Happy Birthday!!",
            'caption': "Many many happy returns of the day",
            'tags': ["ram", "Hari", "Nishan", "Salina"]
        },
        {
            'title': "Congratulations!!",
            'caption': "Many many congratulations!!",
            'tags': ["Nishan", "Salina"]
        },
        {
            'title': "Happy New Year!!",
            'caption': "huji hjiskhuen hdudjefpvnuhed hdcucdhiedp udhfdif ifidjffefhbufhla cenfdAD dni fnaeifdn kanhdnfidh  ",
            'tags': ["Hari", "Nishan", "Salina"]
        }

    ]
    demo = ""
    context = {
        'data': posts_data,
        'user_role': user_role,
        'demo': demo
    }
    return render(request, "app/posts.html", context)