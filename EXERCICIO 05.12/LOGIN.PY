def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    elif request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        # Verificar se existe no banco
        try:
            user = Usuario.objects.get(email=email, senha=senha)
            return HttpResponse(f'Login bem sucedido! Bem-vindo, {user.email}')
        except Usuario.DoesNotExist:
            return HttpResponse("Usuário ou senha incorretos.")