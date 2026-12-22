import asyncio
from django.http import JsonResponse


async def tarefa(request):
    print('Início da espera')
    await asyncio.sleep(0.1)
    print('Fim da espera')
    return JsonResponse({'status': 'concluído'})
