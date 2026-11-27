from datetime import date
from django.db.models import Sum
from .models import Alerta, LimiteCategoria, Transacao, VinculoResponsavel


def idade(nascimento, hoje=None):
    hoje = hoje or date.today()
    return hoje.year - nascimento.year - ((hoje.month, hoje.day) < (nascimento.month, nascimento.day))


def eh_menor(user):
    perfil = getattr(user, 'perfil', None)
    return bool(perfil and perfil.nascimento and idade(perfil.nascimento) < 18)


def conta_ativa(user):
    """RN02: menor de idade so tem a conta plenamente ativa apos o responsavel confirmar o vinculo."""
    if not eh_menor(user):
        return True
    return VinculoResponsavel.objects.filter(jovem=user, confirmado=True).exists()


def verificar_alertas(usuario, categoria, data):
    """Grava os alertas de 80% e 100% do limite da categoria no mes de `data`.

    Cada nivel e gravado uma unica vez por categoria/mes. Devolve so os alertas novos.
    """
    limite = LimiteCategoria.objects.filter(usuario=usuario, categoria=categoria, mes=0, ano=0).first()
    if not limite or not limite.valor:
        return []
    gasto = Transacao.objects.filter(
        usuario=usuario, tipo='D', categoria=categoria,
        data__month=data.month, data__year=data.year,
    ).aggregate(v=Sum('valor'))['v'] or 0
    pct = int(gasto / limite.valor * 100)
    novos = []
    for nivel, minimo in (('A', 80), ('L', 100)):
        if pct >= minimo:
            alerta, criado = Alerta.objects.get_or_create(
                usuario=usuario, categoria=categoria, mes=data.month, ano=data.year, nivel=nivel,
                defaults={'percentual': pct, 'valor_gasto': gasto, 'valor_limite': limite.valor})
            if criado:
                novos.append(alerta)
    return novos
