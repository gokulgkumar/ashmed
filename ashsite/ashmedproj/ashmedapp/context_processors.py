from .models import ContactDetails, SocialMedia

def common_context(request):
    return {
        'c_details': ContactDetails.objects.first(),
        'sm_details': SocialMedia.objects.first(),
    }