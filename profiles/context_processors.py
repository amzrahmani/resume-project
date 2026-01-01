from .models import Profile_module

def profile_context(request):
    profile = Profile_module.objects.filter(is_active=True).first()
    return {'profile': profile}
