from django.contrib.auth import authenticate, login, get_user_model ,logout
from django.views.decorators.debug import sensitive_post_parameters
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.tokens import default_token_generator
from apps.users.models import PasswordResetRequest, Shopper
from django.contrib.sites.shortcuts import get_current_site
from django.contrib.auth.decorators import login_required
from django.utils.encoding import force_bytes, force_str 
from django.views.decorators.cache import never_cache
from django.utils.decorators import method_decorator
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.core.mail import EmailMessage
from django.views.generic import View
from django.urls import reverse_lazy
from django.contrib import messages

User = get_user_model()

@sensitive_post_parameters()
@method_decorator(never_cache, name='dispatch')
class CustomPasswordResetView(View):
    template_name = 'users/reset_password_form.html'
    success_url = reverse_lazy('users:login')
    email_template_name = 'users/reset_password_email.html'
    html_email_template_name = 'users/reset_password_email.html'

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name)

    def post(self, request, *args, **kwargs):
        phone_number = request.POST.get('phone_number')
        if not phone_number:
            messages.error(request, "Le numéro de téléphone est requis.")
            return render(request, self.template_name)

        try:
            user = User.objects.get(phone_number=phone_number)
        except User.DoesNotExist:
            messages.error(request, "Aucun utilisateur trouvé avec ce numéro de téléphone.")
            return render(request, self.template_name)

        # Création de la demande de réinitialisation de mot de passe
        reset_request, created = PasswordResetRequest.objects.get_or_create(
            user=user,
            is_active=True,
        )

        # Envoyer l'e-mail de réinitialisation de mot de passe
        current_site = get_current_site(request)
        mail_subject = 'Réinitialisation de mot de passe'
        message = render_to_string(self.email_template_name, {
            'user': user,
            'domain': current_site.domain,
            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
            'token': default_token_generator.make_token(user),
            'reset_id': reset_request.id,
        })
        to_email = user.email  # Ou utiliser une adresse e-mail personnalisée si disponible
        email = EmailMessage(mail_subject, message, to=[to_email])
        email.send()

        messages.success(request, "Un e-mail de réinitialisation de mot de passe a été envoyé.")
        return render(request, 'users/reset_password_done.html')

def user_login(request):
    if request.method == 'POST':
        phone_number = request.POST['phone_number']
        password = request.POST['password']
        user = authenticate(request, phone_number=phone_number, password=password)

        if user is not None:
            login(request, user)
            return redirect('store:home')
        else:
            messages.error(request, 'Identifiants invalides.')
            return render(request, 'users/login.html')
    else:
        return render(request, 'users/login.html')

def user_signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        phone_number = request.POST['phone_number']
        email = request.POST.get('email', '')
        full_name = request.POST.get('full_name', '')

        if not username or not password or not phone_number:
            messages.error(request, "Tous les champs obligatoires doivent être remplis.")
            return render(request, 'users/signup.html')

        # Création de l'utilisateur avec numéro de téléphone
        user = Shopper.objects.create_user(username=username, password=password, phone_number=phone_number, email=email)
        user.full_name = full_name
        user.save()

        messages.success(request, "Inscription réussie. Vous pouvez maintenant vous connecter.")
        return redirect('users:login')
    else:
        return render(request, 'users/signup.html')


@login_required
def shopper_logout(request):
    logout(request)
    return redirect('users:login')
