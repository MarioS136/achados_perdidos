from rest_framework import permissions

class IsOwnerOrAdminItem(permissions.BasePermission):
    """
    Permite editar/deletar apenas o autor do item ou admin.
    """

    def has_object_permission(self, request, view, obj):
        # Qualquer usuário autenticado pode ler
        if request.method in permissions.SAFE_METHODS:
            return True
        # Apenas autor ou admin pode alterar
        return obj.criado_por == request.user or request.user.is_staff


class IsOwnerOrAdminObservation(permissions.BasePermission):
    """
    Permite editar/deletar apenas o autor da observação ou admin.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.criada_por == request.user or request.user.is_staff