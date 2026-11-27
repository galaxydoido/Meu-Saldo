from django import forms
from .models import Transacao, CategoriaFinanceira, MetaFinanceira, LimiteCategoria
from django.utils import timezone
from decimal import Decimal
class TransacaoForm(forms.ModelForm):
    class Meta:
        model=Transacao; fields=['tipo','descricao','valor','categoria','data']
        widgets={'tipo':forms.Select(attrs={'class':'form-control'}),'descricao':forms.TextInput(attrs={'class':'form-control','placeholder':'Ex.: mesada, lanche...'}),'valor':forms.NumberInput(attrs={'class':'form-control','step':'0.01','min':'0.01'}),'categoria':forms.Select(attrs={'class':'form-control'}),'data':forms.DateInput(attrs={'class':'form-control','type':'date'})}
    def __init__(self,*args,usuario=None,**kwargs):
        super().__init__(*args,**kwargs)
        if usuario: self.fields['categoria'].queryset=CategoriaFinanceira.objects.filter(models_q(usuario))
    def clean_valor(self):
        valor=self.cleaned_data['valor']
        if valor <= Decimal('0'):
            raise forms.ValidationError('O valor deve ser maior que zero.')
        return valor
    def clean(self):
        data=super().clean(); categoria=data.get('categoria'); tipo=data.get('tipo')
        if categoria and tipo and categoria.tipo not in (tipo,'A'):
            self.add_error('categoria','Essa categoria não corresponde ao tipo selecionado.')
        return data
def models_q(usuario):
    from django.db.models import Q
    return Q(usuario=usuario)|Q(usuario__isnull=True)
class MetaForm(forms.ModelForm):
    def clean_prazo(self):
        prazo=self.cleaned_data['prazo']
        if self.instance.pk and prazo==self.instance.prazo: return prazo  # prazo nao alterado na edicao
        if prazo <= timezone.localdate():
            raise forms.ValidationError('A data limite deve ser futura.')
        return prazo
    class Meta:
        model=MetaFinanceira; fields=['nome','valor_alvo','prazo']
        widgets={'nome':forms.TextInput(attrs={'class':'form-control'}),'valor_alvo':forms.NumberInput(attrs={'class':'form-control','min':'0.01','step':'0.01'}),'prazo':forms.DateInput(attrs={'class':'form-control','type':'date'})}
class LimiteForm(forms.ModelForm):
    class Meta:
        model=LimiteCategoria; fields=['categoria','valor']
        widgets={'categoria':forms.Select(attrs={'class':'form-control'}),'valor':forms.NumberInput(attrs={'class':'form-control','min':'0.01','step':'0.01'})}
    def __init__(self,*args,usuario=None,**kwargs):
        super().__init__(*args,**kwargs)
        if usuario: self.fields['categoria'].queryset=CategoriaFinanceira.objects.filter(tipo__in=['D','A']).filter(models_q(usuario))
