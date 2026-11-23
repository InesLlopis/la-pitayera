from django.views.generic import TemplateView

# UD5.3
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required


# Create your views here.
class HomeView(TemplateView):
    template_name = 'common/home.html'

# UD5.3
@method_decorator(login_required, name="dispatch")
class PanelView(TemplateView):
    template_name = 'common/panel.html'