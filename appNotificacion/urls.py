from django.urls import path
from django.contrib.auth.decorators import user_passes_test

from . import views as notificacion

permitir_admin_y_staff = user_passes_test(
    lambda u: u.is_active and (u.is_superuser or u.is_staff)
)
solo_superuser = user_passes_test(
    lambda u: u.is_active and u.is_superuser
)

urlpatterns = [

    # ── Gestión de notificaciones ─────────────────────────────────────────────
    path(
        'notificaciones/<int:ccpp_id>/',
        permitir_admin_y_staff(notificacion.gestion_notificaciones),
        name='gestion_notificaciones',
    ),
    path(
        'notificaciones/<int:ccpp_id>/auto/<int:anio>/<str:mes>/<int:unidad_id>/',
        permitir_admin_y_staff(notificacion.gestion_notificaciones_auto),
        name='gestion_notificaciones_auto',
    ),
    path(
        'notificaciones/<int:ccpp_id>/crear/',
        permitir_admin_y_staff(notificacion.crear_notificacion),
        name='crear_notificacion',
    ),
    path(
        'notificaciones/<int:ccpp_id>/actualizar-respuesta/<int:notificacion_id>/',
        permitir_admin_y_staff(notificacion.actualizar_respuesta),
        name='actualizar_respuesta',
    ),

    # ── Eliminaciones ─────────────────────────────────────────────────────────
    path(
        'notificaciones/eliminar-documento/<int:documento_id>/',
        permitir_admin_y_staff(notificacion.eliminar_documento),
        name='eliminar_documento',
    ),
    path(
        'notificaciones/eliminar-respuesta/<int:notificacion_id>/',
        permitir_admin_y_staff(notificacion.eliminar_respuesta),
        name='eliminar_respuesta',
    ),
    path(
        'notificaciones/eliminar-notificacion/<int:notificacion_id>/',
        permitir_admin_y_staff(notificacion.eliminar_notificacion),
        name='eliminar_notificacion',
    ),

    # ── Correo manual ─────────────────────────────────────────────────────────
    path(
        'get-email-template/',
        permitir_admin_y_staff(notificacion.abrir_formulario_correo),
        name='get_email_template',
    ),
    path(
        'enviar-correo/',
        permitir_admin_y_staff(notificacion.enviar_correo),
        name='enviar_correo',
    ),

    # ── Ficha PDF ─────────────────────────────────────────────────────────────
    path(
        'fichas/<int:ficha_id>/pdf/<int:ccpp_id>/<str:descargar_directo>/',
        permitir_admin_y_staff(notificacion.exportar_ficha_pdf),
        name='exportar_ficha_pdf',
    ),



]