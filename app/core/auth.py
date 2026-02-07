from fastapi import Header, HTTPException, status, Depends


def get_current_user(Authorization: str = Header(None)):
    """
    Header esperado:
    Authorization: Bearer token1234
    """

    if not Authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Falta header Authorization"
        )

    if Authorization != "Bearer token1234":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido"
        )

    # usuario mock
    return {
        "role": "admin"
    }


def admin_required(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tenés permisos de administrador"
        )
    return user
