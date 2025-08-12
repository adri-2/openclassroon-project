from django.shortcuts import render,redirect, HttpResponse
from .forms import LoginForm
from django.contrib.auth import login, authenticate,logout
from django.views.generic import View
# Create your views here.


class LoginPageView(View):
    template_name = "authentication/login.html"
    form_class = LoginForm
    
    def get(self,request):
        form = self.form_class()
        message = ''
        
        return render(request,self.template_name,context={'form':form,'message':message})
    
    def post(self,request):
        form = self.form_class(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],      
            )
            if user is not None:
                login(request,user)
                request.session['username'] = user.username
                request.session['user_id'] = user.id
                # request.se
                
                return redirect('home')
                # message = f'Bonjour, {user.username} !'
            # else:
        message = 'Identifiants invalides.'
            
        return render(request, 'authentication/login.html', context={'form': form,'message':message})

            
    



# def login_page(request):
#     form = LoginForm()
#     message= ''
#     if request.method == 'POST':
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             user = authenticate(
#                 username=form.cleaned_data['username'],
#                 password=form.cleaned_data['password'],      
#             )
#             if user is not None:
#                 login(request,user)
#                 return redirect('home')
#                 # message = f'Bonjour, {user.username} !'
#             # else:
#             message = 'Identifiants invalides.'
            
#     return render(request, 'authentication/login.html', context={'form': form,'message':message})


def logout_user(request):
    logout(request)
    return redirect('login')


def check_data_view(request):
    # Lire la session
    session_user = request.session.get('user', 'Invité')

    # Lire le cookie
    theme_cookie = request.COOKIES.get('theme', 'light')

    return HttpResponse(f"👤 Utilisateur : {session_user} | 🎨 Thème : {theme_cookie}")



def session_cookie_view(request):
    # 🔐 -- SESSION --
    # Enregistrer une valeur dans la session
    request.session['user'] = 'Adrien'

    # Lire la session
    user_from_session = request.session.get('user', 'Invité')

    # 🔐 -- COOKIE --
    # Créer une réponse
    response = HttpResponse(f"Bonjour {user_from_session}, cookie enregistré !")

    # Enregistrer un cookie
    response.set_cookie('theme', 'darkb', max_age=3600)  # expire dans 1 heure
    response.set_cookie('user', f'{request.user}', max_age=3600)  # expire dans 1 heure

    return response
