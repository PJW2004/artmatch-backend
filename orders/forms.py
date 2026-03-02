from django import forms

from .models import Order


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, (forms.CheckboxInput, forms.RadioSelect, forms.CheckboxSelectMultiple)):
                continue
            if isinstance(widget, forms.Select):
                widget.attrs.setdefault('class', 'form-select')
            else:
                widget.attrs.setdefault('class', 'form-control')


class OrderCreateForm(BootstrapFormMixin, forms.ModelForm):
    rental_months = forms.IntegerField(
        min_value=1, max_value=24, required=False,
        label='렌탈 개월수',
        widget=forms.NumberInput(attrs={'placeholder': '1~24개월'}),
    )

    class Meta:
        model = Order
        fields = ['order_type', 'rental_months', 'note']
        widgets = {
            'order_type': forms.RadioSelect,
            'note': forms.Textarea(attrs={'rows': 3, 'placeholder': '배송 요청사항 등'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        order_type = cleaned_data.get('order_type')
        rental_months = cleaned_data.get('rental_months')

        if order_type == 'rental' and not rental_months:
            self.add_error('rental_months', '렌탈 주문 시 개월수를 입력해주세요.')

        if order_type == 'purchase':
            cleaned_data['rental_months'] = None

        return cleaned_data
