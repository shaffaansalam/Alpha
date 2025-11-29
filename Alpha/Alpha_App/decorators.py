# from django.shortcuts import redirect
# from functools import wraps

# def tutor_required(view_func):
#     @wraps(view_func)
#     def wrap(request, *args, **kwargs):
#         if not request.user.is_authenticated:
#             return redirect("tutor_login")   

#         if hasattr(request.user, "profile") and request.user.profile.role == "tutor":
#             return view_func(request, *args, **kwargs)

#         return redirect("no_permission")
#     return wrap


# def student_required(view_func):
#     @wraps(view_func)
#     def wrap(request, *args, **kwargs):
#         if not request.user.is_authenticated:
#             return redirect("student_login")

#         if hasattr(request.user, "profile") and request.user.profile.role == "student":
#             return view_func(request, *args, **kwargs)

#         return redirect("no_permission")
#     return wrap

