from django.contrib.auth.signals  import user_logged_in,user_logged_in,user_logged_out,user_login_failed
from django.contrib.auth.models import User
from django.db.backends.signals import connection_created
from django.dispatch import receiver
from django.db.models.signals import pre_save, pre_delete, pre_init,post_save,post_delete,post_init

@receiver(user_logged_in,sender=User)
def login_success(sender, request, user, **kwargs):
    print('----------------')
    print('log signal>>>Run Intro')
    print('sender---------------',sender)
    print('user_pass---------------',user.password)
    print('user---------------', user)
    print('----------------',request)
    print('--kwargs--------------',kwargs)

#user_logged_in.connect(login_success,sender=User)
@receiver(user_logged_out,sender=User)
def log_out(sender, request, user, **kwargs):
    print('----------------')
    print('logout signal>>>Run Intro')
    print('sender---------------',sender)
    print('user---------------', user)
    print('----------------',request)
    print('--kwargs--------------',kwargs)
#
# #user_logged_out.connect(log_out,sender=User)

@receiver(user_login_failed)
def login_failed(sender, request, credentials, **kwargs):
    print('----------------')
    print('login_failed signal>>>Run Intro')
    print('sender---------------',sender)
    print('--credentials--------------', credentials)
    print('----------------',request)
    print('--kwargs--------------',kwargs)

#user_login_failed.connect(login_failed)

@receiver(pre_save,sender=User)
def at_begining_save(sender,instance, **kwargs):
    print('----------------')
    print('pre save>>>Run Intro')
    print('sender---------------', sender)
    print('--instance--------------', instance)
    print('--kwargs--------------', kwargs)

# pre_save.connect(at_begining_save,sender=User)
@receiver(post_save,sender=User)
def at_ending_save(sender,instance,created, **kwargs):
    if created:
        print('----------------')
        print('post_save>>>Run Intro')
        print('new record')
        print('sender---------------', sender)
        print('--instance--------------', instance)
        print('--kwargs--------------', kwargs)
        print('--new record--------------', created)
    else:
        print('----------------')
        print('----------------')
        print('post_save>>>Run Intro')
        print('new record')
        print('sender---------------', sender)
        print('--instance--------------', instance)
        print('--kwargs--------------', kwargs)
        print('--new record--------------', created)

# post_save.connect(at_ending_save,sender=User)

@receiver(pre_delete,sender=User)
def at_begining_save(sender,instance, **kwargs):
    print('----------------')
    print('pre dlt>>>Run Intro')
    print('sender---------------', sender)
    print('--instance--------------', instance)
    print('--kwargs--------------', kwargs)

@receiver(post_delete,sender=User)
def at_ending_save(sender,instance, **kwargs):
    print('----------------')
    print('post_delete>>>Run Intro')
    print('sender---------------', sender)
    print('--instance--------------', instance)
    print('--kwargs--------------', kwargs)

#
@receiver(pre_init,sender=User)
def at_begining_save(sender,arg, **kwargs):
    print('----------------')
    print('pre init>>>Run Intro')
    print('sender---------------', sender)
    print('--arg--------------', arg)
    print('--kwargs--------------', kwargs)

@receiver(post_init,sender=User)
def at_ending_save(sender,arg, **kwargs):
    print('----------------')
    print('post init>>>Run Intro')
    print('sender---------------', sender)
    print('--arg--------------', arg)
    print('--kwargs--------------', kwargs)

from django.core.signals import request_started, request_finished, got_request_exception
@receiver(request_started)
def at_begining_request(sender,environ, **kwargs):
    print('----------------')
    print(' begining>>>Run Intro')
    print('sender---------------', sender)
    print('--arg--------------', environ)
    print('--kwargs--------------', kwargs)
@receiver(request_finished)
def at_enging_request(sender,environ, **kwargs):
    print('----------------')
    print(' end>>>Run Intro')
    print('sender---------------', sender)
    print('--arg--------------', environ)
    print('--kwargs--------------', kwargs)
@receiver(got_request_exception)
def at_exc_request(sender,request, **kwargs):
    print('----------------')
    print(' exc>>>Run Intro')
    print('sender---------------', sender)
    print('--arg--------------', request)
    print('--kwargs--------------', kwargs)

from django.db.models.signals import pre_migrate,post_migrate

@receiver(pre_migrate)
def before_install_app(sender, app_config, verbosity, interactive, using, plan,apps,**kwargs):
    print('----------------')
    print('before install>>>Run Intro')
    print('sender---------------', sender)
    print('--apps--------------', apps)
    print('verbosity--------------', verbosity)
    print('interactive--------------', interactive)
    print('using--------------', using)
    print('plan--------------', plan)
    print('kwargs--------------', kwargs)
    print('--------------',app_config)



@receiver(connection_created)
def connt_db(sender,connection, **kwargs):
    print('----------------')
    print(' end>>>Run Intro')
    print('sender---------------', sender)
    print('--arg--------------',connection)
    print('--kwargs--------------', kwargs)