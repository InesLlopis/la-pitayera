from django.views.generic import ListView, DetailView
from billing.models import Cliente, Factura, Cobro

# UD4.2.a
from django.views.generic import TemplateView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

# UD4.2.d, UD4.2.f, UD4.2.h, UD4.2.i
from common.mixins import CreateUpdateContextMixin, DeleteMixin, CobroMixin, OrderingByIdMixin
from django.contrib.messages.views import SuccessMessageMixin

# UD4.4.c
from .forms import ClienteCreateUpdateForm, FacturaCreateUpdateForm, CobroCreateUpdateForm

# UD5.3
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required

# UD5.3
@method_decorator(login_required, name="dispatch")
class ClienteListView(OrderingByIdMixin, ListView): # UD4.2.i
    model = Cliente
    template_name = 'billing/cliente_list.html'
    titulo_lista = 'Clientes'
    # UD3.8.b
    paginate_by = 5
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_lista'] = self.titulo_lista
        return context

# UD5.3
@method_decorator(login_required, name="dispatch")
class ClienteDetailView(DetailView):
    model = Cliente
    template_name = 'billing/cliente_detail.html'

# UD5.3
@method_decorator(login_required, name="dispatch")
class FacturaListView(OrderingByIdMixin, ListView): # UD4.2.i
    model = Factura
    template_name = 'billing/factura_list.html'
    titulo_lista = 'Factura'
    # UD3.8.b
    paginate_by = 5
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_lista'] = self.titulo_lista
        return context

# UD5.3
@method_decorator(login_required, name="dispatch")
class FacturaDetailView(DetailView):
    model = Factura
    template_name = 'billing/factura_detail.html'

# UD5.3
@method_decorator(login_required, name="dispatch")
class CobroListView(OrderingByIdMixin, ListView): # UD4.2.i
    model = Cobro
    template_name = 'billing/cobro_list.html'
    titulo_lista = 'Cobros'
    # UD3.8.b
    paginate_by = 5
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_lista'] = self.titulo_lista
        return context

# UD5.3
@method_decorator(login_required, name="dispatch")
class CobroDetailView(DetailView):
    model = Cobro
    template_name = 'billing/cobro_detail.html'


# UD4.2

# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class ClienteCreateView(SuccessMessageMixin, CreateUpdateContextMixin, CreateView): # UD4.2.d
    # model = Cliente
    # fields = ['nombre', 'apellidos', 'nif', 'email']
    
    # UD4.4.c
    form_class = ClienteCreateUpdateForm
    # UD4.2.c
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear cliente'
    titulo_actualizacion = None
    url_borrado = None
    
    # URLs para breadcrums
    url_lista = 'cliente_list'
    titulo_lista = 'Lista de Clientes'

    
    def get_success_url(self):
        object = self.object
        return reverse_lazy('cliente_update', kwargs={'pk': object.id})
    
    # UD4.4.a
    def get_success_message(self, cleaned_data):
            return "'{}' creado correctamente".format(str(self.object))

# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class ClienteUpdateView(SuccessMessageMixin, CreateUpdateContextMixin, UpdateView): # UD4.2.d
    model = Cliente
    # fields = ['nombre', 'apellidos', 'nif', 'email']
    
    # UD4.4.c
    form_class = ClienteCreateUpdateForm
    # UD4.2.c
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar cliente'
    url_borrado = 'cliente_delete'
    
    # URLs para breadcrums
    url_lista = 'cliente_list'
    titulo_lista = 'Lista de Clientes'


    
    def get_success_url(self):
        object = self.object
        return reverse_lazy('cliente_update', kwargs={'pk': object.id})
    
    # UD4.4.a
    def get_success_message(self, cleaned_data):
        return "'{}' actualizado correctamente".format(str(self.object))

# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class ClienteDeleteView(DeleteMixin, DeleteView): # UD4.2.f
    model = Cliente
    success_url = reverse_lazy('cliente_list')
    
    # UD4.2.e
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar cliente'
    mensaje_confirmacion = '¿Estás seguro de que deseas eliminar este cliente?'


# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class FacturaCreateView(SuccessMessageMixin, CreateUpdateContextMixin, CreateView): # UD4.2.d
    # model = Factura
    # fields = ['cliente', 'n_factura', 'concepto', 'fecha', 'total']
    
    # UD4.4.c
    form_class = FacturaCreateUpdateForm
    # UD4.2.c    
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear factura'
    titulo_actualizacion = None
    url_borrado = None
    
    # URLs para breadcrums
    url_lista = 'factura_list'
    titulo_lista = 'Lista de Facturas'


    def get_success_url(self):
        object = self.object
        return reverse_lazy('factura_update', kwargs={'pk': object.id})
    
    # UD4.4.a
    def get_success_message(self, cleaned_data):
            return "'{}' creada correctamente".format(str(self.object))
        
    
# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class FacturaUpdateView(SuccessMessageMixin, CreateUpdateContextMixin, UpdateView): # UD4.2.d
    model = Factura
    # fields = ['cliente', 'n_factura', 'concepto', 'fecha', 'total']
    
    # UD4.4.c
    form_class = FacturaCreateUpdateForm

    # UD4.2.c
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar factura'
    url_borrado = 'factura_delete'
    
    # URLs para breadcrums
    url_lista = 'factura_list'
    titulo_lista = 'Lista de Facturas'


    def get_success_url(self):
        object = self.object
        return reverse_lazy('factura_update', kwargs={'pk': object.id})
    
    # UD4.4.a
    def get_success_message(self, cleaned_data):
        return "'{}' actualizada correctamente".format(str(self.object))

# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class FacturaDeleteView(DeleteMixin, DeleteView): # UD4.2.f
    model = Factura
    success_url = reverse_lazy('factura_list')
    
    # UD4.2.e
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar factura'
    mensaje_confirmacion = '¿Estás seguro de que deseas eliminar esta factura?'


# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class CobroCreateView(SuccessMessageMixin, CobroMixin, CreateUpdateContextMixin, CreateView): # UD4.2.d y UD4.2.g
    # model = Cobro
    # fields = ['factura', 'fecha', 'importe']
    
    # UD4.4.c
    form_class = CobroCreateUpdateForm

    # UD4.2.c    
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear cobro'
    titulo_actualizacion = None
    url_borrado = None
    
    # URLs para breadcrums
    url_lista = 'cobro_list'
    titulo_lista = 'Lista de Cobros'


    def get_success_url(self):
        object = self.object
        return reverse_lazy('cobro_update', kwargs={'pk': object.id})
    
    # 4.4.a
    def get_success_message(self, cleaned_data):
        return "'{}' creado correctamente".format(str(self.object))


# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class CobroUpdateView(SuccessMessageMixin, CobroMixin, CreateUpdateContextMixin, UpdateView): # UD4.2.d y UD4.2.g
    model = Cobro
    # fields = ['factura', 'fecha', 'importe']
    
    # UD4.4.c
    form_class = CobroCreateUpdateForm

    # UD4.2.c
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar cobro'
    url_borrado = 'cobro_delete'
    
    # URLs para breadcrums
    url_lista = 'cobro_list'
    titulo_lista = 'Lista de Cobros'


    def get_success_url(self):
        object = self.object
        return reverse_lazy('cobro_update', kwargs={'pk': object.id})
    
    # UD4.4.a
    def get_success_message(self, cleaned_data):
        return "'{}' actualizado correctamente".format(str(self.object))

# UD4.2.a
# UD5.3
@method_decorator(login_required, name="dispatch")
class CobroDeleteView(DeleteMixin, DeleteView): # UD4.2.f
    model = Cobro
    success_url = reverse_lazy('cobro_list')
    
    # UD4.2.e
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar cobro'
    mensaje_confirmacion = '¿Estás seguro de que deseas eliminar este cobro?'
