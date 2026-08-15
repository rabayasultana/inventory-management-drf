# from rest_framework.permissions import BasePermission, SAFE_METHODS


# class IsOwnerOrReadOnly(BasePermission):
#     """
#     Authenticated users can read.
#     Staff users can modify products, categories, customers and invoices.
#     """
#     def has_permission(self, request, view):
#         if not request.user or not request.user.is_authenticated:
#             return False
#         if request.method in SAFE_METHODS:
#             return True
#         return request.user.is_staff
    



from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAuthenticatedOrReadOnly(BasePermission):
    """
    Anyone can view.
    Only authenticated users can modify.
    """

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return (
            request.user
            and request.user.is_authenticated
        )