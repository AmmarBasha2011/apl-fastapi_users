"""مولّد تلقائياً — مكتبة fastapi_users لـ APL.

إدارة المستخدمين في فاست إيه بي آي.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_users، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_USERS_FUNCS = {
    "فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اسم_إلى_ستراتيجي_فاريابل_اسم": "fastapi_users.authentication.authenticator.name_to_strategy_variable_name",
    "فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اسم_إلى_فاريابل_اسم": "fastapi_users.authentication.authenticator.name_to_variable_name",
    "فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اوثينتيكاتور": "fastapi_users.authentication.authenticator.Authenticator",
    "فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اوثينتيكاتور_كورينت_وسير": "fastapi_users.authentication.authenticator.Authenticator.current_user",
    "فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اوثينتيكاتور_كورينت_وسير_توكين": "fastapi_users.authentication.authenticator.Authenticator.current_user_token",
    "فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_دوبليكات_باكيند_ناميس_خطأ": "fastapi_users.authentication.authenticator.DuplicateBackendNamesError",
    "فاست_مستخدمين_اوثينتيكاتيون_باكيند_اوثينتيكاتيون_باكيند": "fastapi_users.authentication.backend.AuthenticationBackend",
    "فاست_مستخدمين_اوثينتيكاتيون_باكيند_اوثينتيكاتيون_باكيند_لوجاوت": "fastapi_users.authentication.backend.AuthenticationBackend.logout",
    "فاست_مستخدمين_اوثينتيكاتيون_باكيند_اوثينتيكاتيون_باكيند_لوجين": "fastapi_users.authentication.backend.AuthenticationBackend.login",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت": "fastapi_users.authentication.transport.base.Transport",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_لوجاوت_ريسبونس": "fastapi_users.authentication.transport.base.Transport.get_logout_response",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_لوجين_ريسبونس": "fastapi_users.authentication.transport.base.Transport.get_login_response",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_وبينابي_لوجاوت_ريسبونسيس_سوكسيس": "fastapi_users.authentication.transport.base.Transport.get_openapi_logout_responses_success",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_وبينابي_لوجين_ريسبونسيس_سوكسيس": "fastapi_users.authentication.transport.base.Transport.get_openapi_login_responses_success",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_لوجاوت_نوت_سوبورتيد_خطأ": "fastapi_users.authentication.transport.base.TransportLogoutNotSupportedError",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت": "fastapi_users.authentication.transport.bearer.BearerTransport",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_لوجاوت_ريسبونس": "fastapi_users.authentication.transport.bearer.BearerTransport.get_logout_response",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_لوجين_ريسبونس": "fastapi_users.authentication.transport.bearer.BearerTransport.get_login_response",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_وبينابي_لوجاوت_ريسبونسيس_سوكسيس": "fastapi_users.authentication.transport.bearer.BearerTransport.get_openapi_logout_responses_success",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_وبينابي_لوجين_ريسبونسيس_سوكسيس": "fastapi_users.authentication.transport.bearer.BearerTransport.get_openapi_login_responses_success",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ريسبونس": "fastapi_users.authentication.transport.bearer.BearerResponse",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت": "fastapi_users.authentication.transport.cookie.CookieTransport",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_لوجاوت_ريسبونس": "fastapi_users.authentication.transport.cookie.CookieTransport.get_logout_response",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_لوجين_ريسبونس": "fastapi_users.authentication.transport.cookie.CookieTransport.get_login_response",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_وبينابي_لوجاوت_ريسبونسيس_سوكسيس": "fastapi_users.authentication.transport.cookie.CookieTransport.get_openapi_logout_responses_success",
    "فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_وبينابي_لوجين_ريسبونسيس_سوكسيس": "fastapi_users.authentication.transport.cookie.CookieTransport.get_openapi_login_responses_success",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي": "fastapi_users.authentication.strategy.base.Strategy",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_اقرأ_توكين": "fastapi_users.authentication.strategy.base.Strategy.read_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_اكتب_توكين": "fastapi_users.authentication.strategy.base.Strategy.write_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_ديستروي_توكين": "fastapi_users.authentication.strategy.base.Strategy.destroy_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_ديستروي_نوت_سوبورتيد_خطأ": "fastapi_users.authentication.strategy.base.StrategyDestroyNotSupportedError",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي": "fastapi_users.authentication.strategy.jwt.JWTStrategy",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_اقرأ_توكين": "fastapi_users.authentication.strategy.jwt.JWTStrategy.read_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_اكتب_توكين": "fastapi_users.authentication.strategy.jwt.JWTStrategy.write_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_ديستروي_توكين": "fastapi_users.authentication.strategy.jwt.JWTStrategy.destroy_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_ديستروي_نوت_سوبورتيد_خطأ": "fastapi_users.authentication.strategy.jwt.JWTStrategyDestroyNotSupportedError",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس": "fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_إنشاء": "fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.create",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_احذف": "fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.delete",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_جلب_حسب_توكين": "fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.get_by_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_حدّث": "fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.update",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي": "fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي_اقرأ_توكين": "fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy.read_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي_اكتب_توكين": "fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy.write_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي_ديستروي_توكين": "fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy.destroy_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_موديلس_اكسيس_توكين_بروتوكول": "fastapi_users.authentication.strategy.db.models.AccessTokenProtocol",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي": "fastapi_users.authentication.strategy.redis.RedisStrategy",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي_اقرأ_توكين": "fastapi_users.authentication.strategy.redis.RedisStrategy.read_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي_اكتب_توكين": "fastapi_users.authentication.strategy.redis.RedisStrategy.write_token",
    "فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي_ديستروي_توكين": "fastapi_users.authentication.strategy.redis.RedisStrategy.destroy_token",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير": "fastapi_users.password.PasswordHelper",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول": "fastapi_users.password.PasswordHelperProtocol",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول_جينيرات": "fastapi_users.password.PasswordHelperProtocol.generate",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول_فيريفي_اند_حدّث": "fastapi_users.password.PasswordHelperProtocol.verify_and_update",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول_هاش": "fastapi_users.password.PasswordHelperProtocol.hash",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_جينيرات": "fastapi_users.password.PasswordHelper.generate",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_فيريفي_اند_حدّث": "fastapi_users.password.PasswordHelper.verify_and_update",
    "فاست_مستخدمين_باسورد_باسورد_هيلبير_هاش": "fastapi_users.password.PasswordHelper.hash",
    "فاست_مستخدمين_جوت_جينيرات_جوت": "fastapi_users.jwt.generate_jwt",
    "فاست_مستخدمين_جوت_ديكود_جوت": "fastapi_users.jwt.decode_jwt",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس": "fastapi_users.db.base.BaseUserDatabase",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_أضف_وث_اكاونت": "fastapi_users.db.base.BaseUserDatabase.add_oauth_account",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_إنشاء": "fastapi_users.db.base.BaseUserDatabase.create",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_احذف": "fastapi_users.db.base.BaseUserDatabase.delete",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_جلب": "fastapi_users.db.base.BaseUserDatabase.get",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_جلب_حسب_وث_اكاونت": "fastapi_users.db.base.BaseUserDatabase.get_by_oauth_account",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_جلب_حسب_يميل": "fastapi_users.db.base.BaseUserDatabase.get_by_email",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_حدّث": "fastapi_users.db.base.BaseUserDatabase.update",
    "فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_حدّث_وث_اكاونت": "fastapi_users.db.base.BaseUserDatabase.update_oauth_account",
    "فاست_مستخدمين_راوتير_اوث_جلب_اوث_راوتير": "fastapi_users.router.auth.get_auth_router",
    "فاست_مستخدمين_راوتير_ريجيستير_جلب_ريجيستير_راوتير": "fastapi_users.router.register.get_register_router",
    "فاست_مستخدمين_راوتير_ريسيت_جلب_ريسيت_باسورد_راوتير": "fastapi_users.router.reset.get_reset_password_router",
    "فاست_مستخدمين_راوتير_فيريفي_جلب_فيريفي_راوتير": "fastapi_users.router.verify.get_verify_router",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود": "fastapi_users.router.common.ErrorCode",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_ريسون_موديل": "fastapi_users.router.common.ErrorCodeReasonModel",
    "فاست_مستخدمين_راوتير_كومون_خطأ_موديل": "fastapi_users.router.common.ErrorModel",
    "فاست_مستخدمين_راوتير_وسيرس_جلب_وسيرس_راوتير": "fastapi_users.router.users.get_users_router",
    "فاست_مستخدمين_ستشيماس_أساس_O_اوث_اكاونت": "fastapi_users.schemas.BaseOAuthAccount",
    "فاست_مستخدمين_ستشيماس_أساس_O_اوث_اكاونت_ميكسين": "fastapi_users.schemas.BaseOAuthAccountMixin",
    "فاست_مستخدمين_ستشيماس_أساس_وسير": "fastapi_users.schemas.BaseUser",
    "فاست_مستخدمين_ستشيماس_أساس_وسير_إنشاء": "fastapi_users.schemas.BaseUserCreate",
    "فاست_مستخدمين_ستشيماس_أساس_وسير_حدّث": "fastapi_users.schemas.BaseUserUpdate",
    "فاست_مستخدمين_ستشيماس_إنشاء_حدّث_قاموس_موديل": "fastapi_users.schemas.CreateUpdateDictModel",
    "فاست_مستخدمين_ستشيماس_إنشاء_حدّث_قاموس_موديل_إنشاء_حدّث_قاموس": "fastapi_users.schemas.CreateUpdateDictModel.create_update_dict",
    "فاست_مستخدمين_ستشيماس_إنشاء_حدّث_قاموس_موديل_إنشاء_حدّث_قاموس_سوبيروسير": "fastapi_users.schemas.CreateUpdateDictModel.create_update_dict_superuser",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس": "fastapi_users.fastapi_users.FastAPIUsers",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_اوث_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_auth_router",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_ريجيستير_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_register_router",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_ريسيت_باسورد_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_reset_password_router",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_فيريفي_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_verify_router",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_وث_اسوسيات_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_oauth_associate_router",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_وث_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_oauth_router",
    "فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_وسيرس_راوتير": "fastapi_users.fastapi_users.FastAPIUsers.get_users_router",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير": "fastapi_users.manager.BaseUserManager",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_إنشاء": "fastapi_users.manager.BaseUserManager.create",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_احذف": "fastapi_users.manager.BaseUserManager.delete",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_اوثينتيكات": "fastapi_users.manager.BaseUserManager.authenticate",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_بارس_يد": "fastapi_users.manager.BaseUserManager.parse_id",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_جلب": "fastapi_users.manager.BaseUserManager.get",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_جلب_حسب_وث_اكاونت": "fastapi_users.manager.BaseUserManager.get_by_oauth_account",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_جلب_حسب_يميل": "fastapi_users.manager.BaseUserManager.get_by_email",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_حدّث": "fastapi_users.manager.BaseUserManager.update",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_ريسيت_باسورد": "fastapi_users.manager.BaseUserManager.reset_password",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_ريكويست_فيريفي": "fastapi_users.manager.BaseUserManager.request_verify",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_احذف": "fastapi_users.manager.BaseUserManager.on_after_delete",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_حدّث": "fastapi_users.manager.BaseUserManager.on_after_update",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_ريجيستير": "fastapi_users.manager.BaseUserManager.on_after_register",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_ريسيت_باسورد": "fastapi_users.manager.BaseUserManager.on_after_reset_password",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_ريكويست_فيريفي": "fastapi_users.manager.BaseUserManager.on_after_request_verify",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_فورجوت_باسورد": "fastapi_users.manager.BaseUserManager.on_after_forgot_password",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_فيريفي": "fastapi_users.manager.BaseUserManager.on_after_verify",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_لوجين": "fastapi_users.manager.BaseUserManager.on_after_login",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_قبل_احذف": "fastapi_users.manager.BaseUserManager.on_before_delete",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_فاليدات_باسورد": "fastapi_users.manager.BaseUserManager.validate_password",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_فورجوت_باسورد": "fastapi_users.manager.BaseUserManager.forgot_password",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_فيريفي": "fastapi_users.manager.BaseUserManager.verify",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_وث_اسوسيات_رد_نداء": "fastapi_users.manager.BaseUserManager.oauth_associate_callback",
    "فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_وث_رد_نداء": "fastapi_users.manager.BaseUserManager.oauth_callback",
    "فاست_مستخدمين_ماناجير_ويديد_ميكسين": "fastapi_users.manager.UUIDIDMixin",
    "فاست_مستخدمين_ماناجير_ويديد_ميكسين_بارس_يد": "fastapi_users.manager.UUIDIDMixin.parse_id",
    "فاست_مستخدمين_ماناجير_ينتيجير_ID_ميكسين": "fastapi_users.manager.IntegerIDMixin",
    "فاست_مستخدمين_ماناجير_ينتيجير_ID_ميكسين_بارس_يد": "fastapi_users.manager.IntegerIDMixin.parse_id",
    "فاست_مستخدمين_موديلس_O_اوث_اكاونت_بروتوكول": "fastapi_users.models.OAuthAccountProtocol",
    "فاست_مستخدمين_موديلس_وسير_O_اوث_بروتوكول": "fastapi_users.models.UserOAuthProtocol",
    "فاست_مستخدمين_موديلس_وسير_بروتوكول": "fastapi_users.models.UserProtocol",
    "فاست_مستخدمين_يكسيبتيونس_فاست_API_وسيرس_استثناء": "fastapi_users.exceptions.FastAPIUsersException",
    "فاست_مستخدمين_يكسيبتيونس_وسير_الريدي_فيريفيد": "fastapi_users.exceptions.UserAlreadyVerified",
    "فاست_مستخدمين_يكسيبتيونس_وسير_الريدي_يكسيستس": "fastapi_users.exceptions.UserAlreadyExists",
    "فاست_مستخدمين_يكسيبتيونس_وسير_نوت_يكسيستس": "fastapi_users.exceptions.UserNotExists",
    "فاست_مستخدمين_يكسيبتيونس_وسير_يناكتيف": "fastapi_users.exceptions.UserInactive",
    "فاست_مستخدمين_يكسيبتيونس_ينفاليد_ID": "fastapi_users.exceptions.InvalidID",
    "فاست_مستخدمين_يكسيبتيونس_ينفاليد_باسورد_استثناء": "fastapi_users.exceptions.InvalidPasswordException",
    "فاست_مستخدمين_يكسيبتيونس_ينفاليد_ريسيت_باسورد_توكين": "fastapi_users.exceptions.InvalidResetPasswordToken",
    "فاست_مستخدمين_يكسيبتيونس_ينفاليد_فيريفي_توكين": "fastapi_users.exceptions.InvalidVerifyToken",
}

FASTAPI_USERS_CONSTS = {
    "فاست_مستخدمين_جوت_JWT_الجوريثم": "fastapi_users.jwt.JWT_ALGORITHM",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_LOGIN_BAD_كريدينتيالس": "fastapi_users.router.common.ErrorCode.LOGIN_BAD_CREDENTIALS",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_LOGIN_USER_NOT_فيريفيد": "fastapi_users.router.common.ErrorCode.LOGIN_USER_NOT_VERIFIED",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_OAUTH_NOT_افيلابل_EMAIL": "fastapi_users.router.common.ErrorCode.OAUTH_NOT_AVAILABLE_EMAIL",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_OAUTH_USER_الريدي_يكسيستس": "fastapi_users.router.common.ErrorCode.OAUTH_USER_ALREADY_EXISTS",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_OAUTH_ينفاليد_STATE": "fastapi_users.router.common.ErrorCode.OAUTH_INVALID_STATE",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_RESET_باسورد_BAD_TOKEN": "fastapi_users.router.common.ErrorCode.RESET_PASSWORD_BAD_TOKEN",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_RESET_باسورد_ينفاليد_باسورد": "fastapi_users.router.common.ErrorCode.RESET_PASSWORD_INVALID_PASSWORD",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_اكسيس_TOKEN_الريدي_منتهي": "fastapi_users.router.common.ErrorCode.ACCESS_TOKEN_ALREADY_EXPIRED",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_اكسيس_TOKEN_ديكود_ERROR": "fastapi_users.router.common.ErrorCode.ACCESS_TOKEN_DECODE_ERROR",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_حدّث_USER_EMAIL_الريدي_يكسيستس": "fastapi_users.router.common.ErrorCode.UPDATE_USER_EMAIL_ALREADY_EXISTS",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_حدّث_USER_ينفاليد_باسورد": "fastapi_users.router.common.ErrorCode.UPDATE_USER_INVALID_PASSWORD",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_ريجيستير_USER_الريدي_يكسيستس": "fastapi_users.router.common.ErrorCode.REGISTER_USER_ALREADY_EXISTS",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_ريجيستير_ينفاليد_باسورد": "fastapi_users.router.common.ErrorCode.REGISTER_INVALID_PASSWORD",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_فيريفي_USER_BAD_TOKEN": "fastapi_users.router.common.ErrorCode.VERIFY_USER_BAD_TOKEN",
    "فاست_مستخدمين_راوتير_كومون_خطأ_كود_فيريفي_USER_الريدي_فيريفيد": "fastapi_users.router.common.ErrorCode.VERIFY_USER_ALREADY_VERIFIED",
    "فاست_مستخدمين_فاستابي_وسيرس_CSRF_TOKEN_كوكي_NAME": "fastapi_users.fastapi_users.CSRF_TOKEN_COOKIE_NAME",
    "فاست_مستخدمين_ماناجير_RESET_باسورد_TOKEN_اودينك": "fastapi_users.manager.RESET_PASSWORD_TOKEN_AUDIENCE",
    "فاست_مستخدمين_ماناجير_فيريفي_USER_TOKEN_اودينك": "fastapi_users.manager.VERIFY_USER_TOKEN_AUDIENCE",
}

IMPORT_MODULES = ['fastapi_users', 'fastapi_users.authentication.authenticator', 'fastapi_users.authentication.backend', 'fastapi_users.authentication.strategy.base', 'fastapi_users.authentication.strategy.db.adapter', 'fastapi_users.authentication.strategy.db.models', 'fastapi_users.authentication.strategy.db.strategy', 'fastapi_users.authentication.strategy.jwt', 'fastapi_users.authentication.strategy.redis', 'fastapi_users.authentication.transport.base', 'fastapi_users.authentication.transport.bearer', 'fastapi_users.authentication.transport.cookie', 'fastapi_users.db.base', 'fastapi_users.exceptions', 'fastapi_users.fastapi_users', 'fastapi_users.jwt', 'fastapi_users.manager', 'fastapi_users.models', 'fastapi_users.password', 'fastapi_users.router.auth', 'fastapi_users.router.common', 'fastapi_users.router.register', 'fastapi_users.router.reset', 'fastapi_users.router.users', 'fastapi_users.router.verify', 'fastapi_users.schemas']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_users)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_USERS_HELP = [
    "# fastapi_users - إدارة المستخدمين في فاست إيه بي آي",
]

_FASTAPI_USERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_users_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_USERS_CONSTS:
        return FASTAPI_USERS_CONSTS[word]
    if word in FASTAPI_USERS_FUNCS:
        return FASTAPI_USERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_USERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_USERS_TOKEN.sub(_fastapi_users_replace, text)
