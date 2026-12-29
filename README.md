Last updated: 2026-12-02

# مكتبة fastapi_users للغة APL

إدارة المستخدمين في فاست إيه بي آي. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_users`.

## التثبيت

```
عمار مكتبة تحميل fastapi_users
```

أو من داخل مشروعك:

```apl
استورد fastapi_users
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_users`، فلازم تكون متسطبة:

```
pip install fastapi-users
```

## الكلمات اللي بتضيفها

**153 عنصراً عربياً** (الدوال: 134، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اسم_إلى_ستراتيجي_فاريابل_اسم` | `fastapi_users.authentication.authenticator.name_to_strategy_variable_name` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اسم_إلى_فاريابل_اسم` | `fastapi_users.authentication.authenticator.name_to_variable_name` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اوثينتيكاتور` | `fastapi_users.authentication.authenticator.Authenticator` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اوثينتيكاتور_كورينت_وسير` | `fastapi_users.authentication.authenticator.Authenticator.current_user` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_اوثينتيكاتور_كورينت_وسير_توكين` | `fastapi_users.authentication.authenticator.Authenticator.current_user_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_اوثينتيكاتور_دوبليكات_باكيند_ناميس_خطأ` | `fastapi_users.authentication.authenticator.DuplicateBackendNamesError` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_باكيند_اوثينتيكاتيون_باكيند` | `fastapi_users.authentication.backend.AuthenticationBackend` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_باكيند_اوثينتيكاتيون_باكيند_لوجاوت` | `fastapi_users.authentication.backend.AuthenticationBackend.logout` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_باكيند_اوثينتيكاتيون_باكيند_لوجين` | `fastapi_users.authentication.backend.AuthenticationBackend.login` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت` | `fastapi_users.authentication.transport.base.Transport` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_لوجاوت_ريسبونس` | `fastapi_users.authentication.transport.base.Transport.get_logout_response` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_لوجين_ريسبونس` | `fastapi_users.authentication.transport.base.Transport.get_login_response` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_وبينابي_لوجاوت_ريسبونسيس_سوكسيس` | `fastapi_users.authentication.transport.base.Transport.get_openapi_logout_responses_success` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_جلب_وبينابي_لوجين_ريسبونسيس_سوكسيس` | `fastapi_users.authentication.transport.base.Transport.get_openapi_login_responses_success` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_أساس_ترانسبورت_لوجاوت_نوت_سوبورتيد_خطأ` | `fastapi_users.authentication.transport.base.TransportLogoutNotSupportedError` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت` | `fastapi_users.authentication.transport.bearer.BearerTransport` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_لوجاوت_ريسبونس` | `fastapi_users.authentication.transport.bearer.BearerTransport.get_logout_response` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_لوجين_ريسبونس` | `fastapi_users.authentication.transport.bearer.BearerTransport.get_login_response` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_وبينابي_لوجاوت_ريسبونسيس_سوكسيس` | `fastapi_users.authentication.transport.bearer.BearerTransport.get_openapi_logout_responses_success` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ترانسبورت_جلب_وبينابي_لوجين_ريسبونسيس_سوكسيس` | `fastapi_users.authentication.transport.bearer.BearerTransport.get_openapi_login_responses_success` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_بيرير_بيرير_ريسبونس` | `fastapi_users.authentication.transport.bearer.BearerResponse` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت` | `fastapi_users.authentication.transport.cookie.CookieTransport` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_لوجاوت_ريسبونس` | `fastapi_users.authentication.transport.cookie.CookieTransport.get_logout_response` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_لوجين_ريسبونس` | `fastapi_users.authentication.transport.cookie.CookieTransport.get_login_response` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_وبينابي_لوجاوت_ريسبونسيس_سوكسيس` | `fastapi_users.authentication.transport.cookie.CookieTransport.get_openapi_logout_responses_success` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ترانسبورت_كوكي_كوكي_ترانسبورت_جلب_وبينابي_لوجين_ريسبونسيس_سوكسيس` | `fastapi_users.authentication.transport.cookie.CookieTransport.get_openapi_login_responses_success` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي` | `fastapi_users.authentication.strategy.base.Strategy` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_اقرأ_توكين` | `fastapi_users.authentication.strategy.base.Strategy.read_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_اكتب_توكين` | `fastapi_users.authentication.strategy.base.Strategy.write_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_ديستروي_توكين` | `fastapi_users.authentication.strategy.base.Strategy.destroy_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_أساس_ستراتيجي_ديستروي_نوت_سوبورتيد_خطأ` | `fastapi_users.authentication.strategy.base.StrategyDestroyNotSupportedError` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي` | `fastapi_users.authentication.strategy.jwt.JWTStrategy` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_اقرأ_توكين` | `fastapi_users.authentication.strategy.jwt.JWTStrategy.read_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_اكتب_توكين` | `fastapi_users.authentication.strategy.jwt.JWTStrategy.write_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_ديستروي_توكين` | `fastapi_users.authentication.strategy.jwt.JWTStrategy.destroy_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_جوت_JWT_ستراتيجي_ديستروي_نوت_سوبورتيد_خطأ` | `fastapi_users.authentication.strategy.jwt.JWTStrategyDestroyNotSupportedError` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس` | `fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_إنشاء` | `fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.create` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_احذف` | `fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.delete` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_جلب_حسب_توكين` | `fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.get_by_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ادابتير_اكسيس_توكين_داتاباس_حدّث` | `fastapi_users.authentication.strategy.db.adapter.AccessTokenDatabase.update` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي` | `fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي_اقرأ_توكين` | `fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy.read_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي_اكتب_توكين` | `fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy.write_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_ستراتيجي_داتاباس_ستراتيجي_ديستروي_توكين` | `fastapi_users.authentication.strategy.db.strategy.DatabaseStrategy.destroy_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_دب_موديلس_اكسيس_توكين_بروتوكول` | `fastapi_users.authentication.strategy.db.models.AccessTokenProtocol` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي` | `fastapi_users.authentication.strategy.redis.RedisStrategy` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي_اقرأ_توكين` | `fastapi_users.authentication.strategy.redis.RedisStrategy.read_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي_اكتب_توكين` | `fastapi_users.authentication.strategy.redis.RedisStrategy.write_token` | دالة |
| `فاست_مستخدمين_اوثينتيكاتيون_ستراتيجي_ريديس_ريديس_ستراتيجي_ديستروي_توكين` | `fastapi_users.authentication.strategy.redis.RedisStrategy.destroy_token` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير` | `fastapi_users.password.PasswordHelper` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول` | `fastapi_users.password.PasswordHelperProtocol` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول_جينيرات` | `fastapi_users.password.PasswordHelperProtocol.generate` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول_فيريفي_اند_حدّث` | `fastapi_users.password.PasswordHelperProtocol.verify_and_update` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_بروتوكول_هاش` | `fastapi_users.password.PasswordHelperProtocol.hash` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_جينيرات` | `fastapi_users.password.PasswordHelper.generate` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_فيريفي_اند_حدّث` | `fastapi_users.password.PasswordHelper.verify_and_update` | دالة |
| `فاست_مستخدمين_باسورد_باسورد_هيلبير_هاش` | `fastapi_users.password.PasswordHelper.hash` | دالة |
| `فاست_مستخدمين_جوت_جينيرات_جوت` | `fastapi_users.jwt.generate_jwt` | دالة |
| `فاست_مستخدمين_جوت_ديكود_جوت` | `fastapi_users.jwt.decode_jwt` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس` | `fastapi_users.db.base.BaseUserDatabase` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_أضف_وث_اكاونت` | `fastapi_users.db.base.BaseUserDatabase.add_oauth_account` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_إنشاء` | `fastapi_users.db.base.BaseUserDatabase.create` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_احذف` | `fastapi_users.db.base.BaseUserDatabase.delete` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_جلب` | `fastapi_users.db.base.BaseUserDatabase.get` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_جلب_حسب_وث_اكاونت` | `fastapi_users.db.base.BaseUserDatabase.get_by_oauth_account` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_جلب_حسب_يميل` | `fastapi_users.db.base.BaseUserDatabase.get_by_email` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_حدّث` | `fastapi_users.db.base.BaseUserDatabase.update` | دالة |
| `فاست_مستخدمين_دب_أساس_أساس_وسير_داتاباس_حدّث_وث_اكاونت` | `fastapi_users.db.base.BaseUserDatabase.update_oauth_account` | دالة |
| `فاست_مستخدمين_راوتير_اوث_جلب_اوث_راوتير` | `fastapi_users.router.auth.get_auth_router` | دالة |
| `فاست_مستخدمين_راوتير_ريجيستير_جلب_ريجيستير_راوتير` | `fastapi_users.router.register.get_register_router` | دالة |
| `فاست_مستخدمين_راوتير_ريسيت_جلب_ريسيت_باسورد_راوتير` | `fastapi_users.router.reset.get_reset_password_router` | دالة |
| `فاست_مستخدمين_راوتير_فيريفي_جلب_فيريفي_راوتير` | `fastapi_users.router.verify.get_verify_router` | دالة |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود` | `fastapi_users.router.common.ErrorCode` | دالة |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_ريسون_موديل` | `fastapi_users.router.common.ErrorCodeReasonModel` | دالة |
| `فاست_مستخدمين_راوتير_كومون_خطأ_موديل` | `fastapi_users.router.common.ErrorModel` | دالة |
| `فاست_مستخدمين_راوتير_وسيرس_جلب_وسيرس_راوتير` | `fastapi_users.router.users.get_users_router` | دالة |
| `فاست_مستخدمين_ستشيماس_أساس_O_اوث_اكاونت` | `fastapi_users.schemas.BaseOAuthAccount` | دالة |
| `فاست_مستخدمين_ستشيماس_أساس_O_اوث_اكاونت_ميكسين` | `fastapi_users.schemas.BaseOAuthAccountMixin` | دالة |
| `فاست_مستخدمين_ستشيماس_أساس_وسير` | `fastapi_users.schemas.BaseUser` | دالة |
| `فاست_مستخدمين_ستشيماس_أساس_وسير_إنشاء` | `fastapi_users.schemas.BaseUserCreate` | دالة |
| `فاست_مستخدمين_ستشيماس_أساس_وسير_حدّث` | `fastapi_users.schemas.BaseUserUpdate` | دالة |
| `فاست_مستخدمين_ستشيماس_إنشاء_حدّث_قاموس_موديل` | `fastapi_users.schemas.CreateUpdateDictModel` | دالة |
| `فاست_مستخدمين_ستشيماس_إنشاء_حدّث_قاموس_موديل_إنشاء_حدّث_قاموس` | `fastapi_users.schemas.CreateUpdateDictModel.create_update_dict` | دالة |
| `فاست_مستخدمين_ستشيماس_إنشاء_حدّث_قاموس_موديل_إنشاء_حدّث_قاموس_سوبيروسير` | `fastapi_users.schemas.CreateUpdateDictModel.create_update_dict_superuser` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس` | `fastapi_users.fastapi_users.FastAPIUsers` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_اوث_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_auth_router` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_ريجيستير_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_register_router` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_ريسيت_باسورد_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_reset_password_router` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_فيريفي_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_verify_router` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_وث_اسوسيات_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_oauth_associate_router` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_وث_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_oauth_router` | دالة |
| `فاست_مستخدمين_فاستابي_وسيرس_فاست_API_وسيرس_جلب_وسيرس_راوتير` | `fastapi_users.fastapi_users.FastAPIUsers.get_users_router` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير` | `fastapi_users.manager.BaseUserManager` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_إنشاء` | `fastapi_users.manager.BaseUserManager.create` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_احذف` | `fastapi_users.manager.BaseUserManager.delete` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_اوثينتيكات` | `fastapi_users.manager.BaseUserManager.authenticate` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_بارس_يد` | `fastapi_users.manager.BaseUserManager.parse_id` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_جلب` | `fastapi_users.manager.BaseUserManager.get` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_جلب_حسب_وث_اكاونت` | `fastapi_users.manager.BaseUserManager.get_by_oauth_account` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_جلب_حسب_يميل` | `fastapi_users.manager.BaseUserManager.get_by_email` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_حدّث` | `fastapi_users.manager.BaseUserManager.update` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_ريسيت_باسورد` | `fastapi_users.manager.BaseUserManager.reset_password` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_ريكويست_فيريفي` | `fastapi_users.manager.BaseUserManager.request_verify` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_احذف` | `fastapi_users.manager.BaseUserManager.on_after_delete` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_حدّث` | `fastapi_users.manager.BaseUserManager.on_after_update` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_ريجيستير` | `fastapi_users.manager.BaseUserManager.on_after_register` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_ريسيت_باسورد` | `fastapi_users.manager.BaseUserManager.on_after_reset_password` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_ريكويست_فيريفي` | `fastapi_users.manager.BaseUserManager.on_after_request_verify` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_فورجوت_باسورد` | `fastapi_users.manager.BaseUserManager.on_after_forgot_password` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_فيريفي` | `fastapi_users.manager.BaseUserManager.on_after_verify` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_بعد_لوجين` | `fastapi_users.manager.BaseUserManager.on_after_login` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_عند_قبل_احذف` | `fastapi_users.manager.BaseUserManager.on_before_delete` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_فاليدات_باسورد` | `fastapi_users.manager.BaseUserManager.validate_password` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_فورجوت_باسورد` | `fastapi_users.manager.BaseUserManager.forgot_password` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_فيريفي` | `fastapi_users.manager.BaseUserManager.verify` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_وث_اسوسيات_رد_نداء` | `fastapi_users.manager.BaseUserManager.oauth_associate_callback` | دالة |
| `فاست_مستخدمين_ماناجير_أساس_وسير_ماناجير_وث_رد_نداء` | `fastapi_users.manager.BaseUserManager.oauth_callback` | دالة |
| `فاست_مستخدمين_ماناجير_ويديد_ميكسين` | `fastapi_users.manager.UUIDIDMixin` | دالة |
| `فاست_مستخدمين_ماناجير_ويديد_ميكسين_بارس_يد` | `fastapi_users.manager.UUIDIDMixin.parse_id` | دالة |
| `فاست_مستخدمين_ماناجير_ينتيجير_ID_ميكسين` | `fastapi_users.manager.IntegerIDMixin` | دالة |
| `فاست_مستخدمين_ماناجير_ينتيجير_ID_ميكسين_بارس_يد` | `fastapi_users.manager.IntegerIDMixin.parse_id` | دالة |
| `فاست_مستخدمين_موديلس_O_اوث_اكاونت_بروتوكول` | `fastapi_users.models.OAuthAccountProtocol` | دالة |
| `فاست_مستخدمين_موديلس_وسير_O_اوث_بروتوكول` | `fastapi_users.models.UserOAuthProtocol` | دالة |
| `فاست_مستخدمين_موديلس_وسير_بروتوكول` | `fastapi_users.models.UserProtocol` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_فاست_API_وسيرس_استثناء` | `fastapi_users.exceptions.FastAPIUsersException` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_وسير_الريدي_فيريفيد` | `fastapi_users.exceptions.UserAlreadyVerified` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_وسير_الريدي_يكسيستس` | `fastapi_users.exceptions.UserAlreadyExists` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_وسير_نوت_يكسيستس` | `fastapi_users.exceptions.UserNotExists` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_وسير_يناكتيف` | `fastapi_users.exceptions.UserInactive` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_ينفاليد_ID` | `fastapi_users.exceptions.InvalidID` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_ينفاليد_باسورد_استثناء` | `fastapi_users.exceptions.InvalidPasswordException` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_ينفاليد_ريسيت_باسورد_توكين` | `fastapi_users.exceptions.InvalidResetPasswordToken` | دالة |
| `فاست_مستخدمين_يكسيبتيونس_ينفاليد_فيريفي_توكين` | `fastapi_users.exceptions.InvalidVerifyToken` | دالة |
| `فاست_مستخدمين_جوت_JWT_الجوريثم` | `fastapi_users.jwt.JWT_ALGORITHM` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_LOGIN_BAD_كريدينتيالس` | `fastapi_users.router.common.ErrorCode.LOGIN_BAD_CREDENTIALS` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_LOGIN_USER_NOT_فيريفيد` | `fastapi_users.router.common.ErrorCode.LOGIN_USER_NOT_VERIFIED` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_OAUTH_NOT_افيلابل_EMAIL` | `fastapi_users.router.common.ErrorCode.OAUTH_NOT_AVAILABLE_EMAIL` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_OAUTH_USER_الريدي_يكسيستس` | `fastapi_users.router.common.ErrorCode.OAUTH_USER_ALREADY_EXISTS` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_OAUTH_ينفاليد_STATE` | `fastapi_users.router.common.ErrorCode.OAUTH_INVALID_STATE` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_RESET_باسورد_BAD_TOKEN` | `fastapi_users.router.common.ErrorCode.RESET_PASSWORD_BAD_TOKEN` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_RESET_باسورد_ينفاليد_باسورد` | `fastapi_users.router.common.ErrorCode.RESET_PASSWORD_INVALID_PASSWORD` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_اكسيس_TOKEN_الريدي_منتهي` | `fastapi_users.router.common.ErrorCode.ACCESS_TOKEN_ALREADY_EXPIRED` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_اكسيس_TOKEN_ديكود_ERROR` | `fastapi_users.router.common.ErrorCode.ACCESS_TOKEN_DECODE_ERROR` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_حدّث_USER_EMAIL_الريدي_يكسيستس` | `fastapi_users.router.common.ErrorCode.UPDATE_USER_EMAIL_ALREADY_EXISTS` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_حدّث_USER_ينفاليد_باسورد` | `fastapi_users.router.common.ErrorCode.UPDATE_USER_INVALID_PASSWORD` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_ريجيستير_USER_الريدي_يكسيستس` | `fastapi_users.router.common.ErrorCode.REGISTER_USER_ALREADY_EXISTS` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_ريجيستير_ينفاليد_باسورد` | `fastapi_users.router.common.ErrorCode.REGISTER_INVALID_PASSWORD` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_فيريفي_USER_BAD_TOKEN` | `fastapi_users.router.common.ErrorCode.VERIFY_USER_BAD_TOKEN` | ثابت |
| `فاست_مستخدمين_راوتير_كومون_خطأ_كود_فيريفي_USER_الريدي_فيريفيد` | `fastapi_users.router.common.ErrorCode.VERIFY_USER_ALREADY_VERIFIED` | ثابت |
| `فاست_مستخدمين_فاستابي_وسيرس_CSRF_TOKEN_كوكي_NAME` | `fastapi_users.fastapi_users.CSRF_TOKEN_COOKIE_NAME` | ثابت |
| `فاست_مستخدمين_ماناجير_RESET_باسورد_TOKEN_اودينك` | `fastapi_users.manager.RESET_PASSWORD_TOKEN_AUDIENCE` | ثابت |
| `فاست_مستخدمين_ماناجير_فيريفي_USER_TOKEN_اودينك` | `fastapi_users.manager.VERIFY_USER_TOKEN_AUDIENCE` | ثابت |
