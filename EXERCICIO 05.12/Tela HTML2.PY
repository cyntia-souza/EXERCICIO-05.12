(h1>Login<h1)

form [action]=("/login/") (method)=("POST")
#(%csrf_token %)
#<input type="email" name="email" placeholder="Digite seu email"><br><br>
#<input type="password" name="senha" placeholder="Digite sua senha"><br><br>

#<button type="submit">Entrar</button>
#</form>