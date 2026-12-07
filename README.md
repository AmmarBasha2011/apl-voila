# مكتبة voila للغة APL

مكتبة voila للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `voila`.

## التثبيت

```
عمار مكتبة تحميل voila
```

أو من داخل مشروعك:

```apl
استورد voila
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `voila`، فلازم تكون متسطبة:

```
pip install voila
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 95، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فويلا_اب_فويلا` | `voila.app.Voila` | دالة |
| `فويلا_اب_فويلا_إيقاف` | `voila.app.Voila.stop` | دالة |
| `فويلا_اب_فويلا_بدء` | `voila.app.Voila.start` | دالة |
| `فويلا_اب_فويلا_سيتوب_تيمبلات_ديرس` | `voila.app.Voila.setup_template_dirs` | دالة |
| `فويلا_اب_فويلا_عشوائي_بورتس` | `voila.app.Voila.random_ports` | دالة |
| `فويلا_اب_فويلا_لاونتش_بروسير` | `voila.app.Voila.launch_browser` | دالة |
| `فويلا_اب_فويلا_ليستين` | `voila.app.Voila.listen` | دالة |
| `فويلا_اب_فويلا_ينيت_سيتينجس` | `voila.app.Voila.init_settings` | دالة |
| `فويلا_اب_فويلا_ينيت_هاندليرس` | `voila.app.Voila.init_handlers` | دالة |
| `فويلا_اب_فويلا_ينيتياليز` | `voila.app.Voila.initialize` | دالة |
| `فويلا_باثس_كوليكت_باثس` | `voila.paths.collect_paths` | دالة |
| `فويلا_باثس_كوليكت_تيمبلات_باثس` | `voila.paths.collect_template_paths` | دالة |
| `فويلا_باثس_كوليكت_ستاتيك_باثس` | `voila.paths.collect_static_paths` | دالة |
| `فويلا_تريهاندلير_فويلا_تري_هاندلير` | `voila.treehandler.VoilaTreeHandler` | دالة |
| `فويلا_تريهاندلير_فويلا_تري_هاندلير_جلب_تيمبلات` | `voila.treehandler.VoilaTreeHandler.get_template` | دالة |
| `فويلا_تريهاندلير_فويلا_تري_هاندلير_جينيرات_باج_تيتل` | `voila.treehandler.VoilaTreeHandler.generate_page_title` | دالة |
| `فويلا_تريهاندلير_فويلا_تري_هاندلير_جينيرات_بريدكرومبس` | `voila.treehandler.VoilaTreeHandler.generate_breadcrumbs` | دالة |
| `فويلا_تريهاندلير_فويلا_تري_هاندلير_فاليدات_ثيم` | `voila.treehandler.VoilaTreeHandler.validate_theme` | دالة |
| `فويلا_تريهاندلير_فويلا_تري_هاندلير_ينيتياليز` | `voila.treehandler.VoilaTreeHandler.initialize` | دالة |
| `فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير` | `voila.request_info_handler.RequestInfoSocketHandler` | دالة |
| `فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير_افتح` | `voila.request_info_handler.RequestInfoSocketHandler.open` | دالة |
| `فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير_سيند_وبداتيس` | `voila.request_info_handler.RequestInfoSocketHandler.send_updates` | دالة |
| `فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير_عند_أغلق` | `voila.request_info_handler.RequestInfoSocketHandler.on_close` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_الو_قائمة_ملف_هاندلير` | `voila.static_file_handler.AllowListFileHandler` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_الو_قائمة_ملف_هاندلير_جلب_ابسولوت_مسار` | `voila.static_file_handler.AllowListFileHandler.get_absolute_path` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_الو_قائمة_ملف_هاندلير_ينيتياليز` | `voila.static_file_handler.AllowListFileHandler.initialize` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير` | `voila.static_file_handler.TemplateStaticFileHandler` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_بارس_ورل_مسار` | `voila.static_file_handler.TemplateStaticFileHandler.parse_url_path` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_جلب_ابسولوت_مسار` | `voila.static_file_handler.TemplateStaticFileHandler.get_absolute_path` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_فاليدات_ابسولوت_مسار` | `voila.static_file_handler.TemplateStaticFileHandler.validate_absolute_path` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_ينيتياليز` | `voila.static_file_handler.TemplateStaticFileHandler.initialize` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_مولتي_ستاتيك_ملف_هاندلير` | `voila.static_file_handler.MultiStaticFileHandler` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_مولتي_ستاتيك_ملف_هاندلير_جلب_ابسولوت_مسار` | `voila.static_file_handler.MultiStaticFileHandler.get_absolute_path` | دالة |
| `فويلا_ستاتيك_ملف_هاندلير_مولتي_ستاتيك_ملف_هاندلير_ينيتياليز` | `voila.static_file_handler.MultiStaticFileHandler.initialize` | دالة |
| `فويلا_سيرفير_يكستينسيون_حمّل_إعداد_ملف` | `voila.server_extension.load_config_file` | دالة |
| `فويلا_شوتدون_كيرنيل_هاندلير_فويلا_شوتدون_كيرنيل_هاندلير` | `voila.shutdown_kernel_handler.VoilaShutdownKernelHandler` | دالة |
| `فويلا_شوتدون_كيرنيل_هاندلير_فويلا_شوتدون_كيرنيل_هاندلير_بوست` | `voila.shutdown_kernel_handler.VoilaShutdownKernelHandler.post` | دالة |
| `فويلا_فويلا_كيرنيل_ماناجير_انتظار_قبل` | `voila.voila_kernel_manager.wait_before` | دالة |
| `فويلا_فويلا_كيرنيل_ماناجير_فويلا_كيرنيل_ماناجير_فاكتوري` | `voila.voila_kernel_manager.voila_kernel_manager_factory` | دالة |
| `فويلا_فويلا_يدينتيتي_بروفيدير_فويلا_لوجين_هاندلير` | `voila.voila_identity_provider.VoilaLoginHandler` | دالة |
| `فويلا_فويلا_يدينتيتي_بروفيدير_فويلا_لوجين_هاندلير_ستاتيك_ورل` | `voila.voila_identity_provider.VoilaLoginHandler.static_url` | دالة |
| `فويلا_فويلا_يدينتيتي_بروفيدير_فويلا_يدينتيتي_بروفيدير` | `voila.voila_identity_provider.VoilaIdentityProvider` | دالة |
| `فويلا_كونفيجوراتيون_فويلا_كونفيجوراتيون` | `voila.configuration.VoilaConfiguration` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير` | `voila.notebook_renderer.NotebookRenderer` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_إنشاء_نوتيبوك` | `voila.notebook_renderer.NotebookRenderer.create_notebook` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جد_كيرنيل_اسم_فور_لانجواج` | `voila.notebook_renderer.NotebookRenderer.find_kernel_name_for_language` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جينيرات_كونتينت_جينيراتور` | `voila.notebook_renderer.NotebookRenderer.generate_content_generator` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جينيرات_كونتينت_نص` | `voila.notebook_renderer.NotebookRenderer.generate_content_str` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جينيرات_كونتينت_هيبريد` | `voila.notebook_renderer.NotebookRenderer.generate_content_hybrid` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_حمّل_نوتيبوك` | `voila.notebook_renderer.NotebookRenderer.load_notebook` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_فيكس_نوتيبوك` | `voila.notebook_renderer.NotebookRenderer.fix_notebook` | دالة |
| `فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_ينيتياليز` | `voila.notebook_renderer.NotebookRenderer.initialize` | دالة |
| `فويلا_هاندلير_أساس_فويلا_هاندلير` | `voila.handler.BaseVoilaHandler` | دالة |
| `فويلا_هاندلير_أساس_فويلا_هاندلير_جلب_تيمبلات` | `voila.handler.BaseVoilaHandler.get_template` | دالة |
| `فويلا_هاندلير_أساس_فويلا_هاندلير_ريندير_تيمبلات` | `voila.handler.BaseVoilaHandler.render_template` | دالة |
| `فويلا_هاندلير_أساس_فويلا_هاندلير_ينيتياليز` | `voila.handler.BaseVoilaHandler.initialize` | دالة |
| `فويلا_هاندلير_فويلا_هاندلير` | `voila.handler.VoilaHandler` | دالة |
| `فويلا_هاندلير_فويلا_هاندلير_جلب_جينيراتور` | `voila.handler.VoilaHandler.get_generator` | دالة |
| `فويلا_هاندلير_فويلا_هاندلير_ريديريكت_إلى_ملف` | `voila.handler.VoilaHandler.redirect_to_file` | دالة |
| `فويلا_هاندلير_فويلا_هاندلير_شاولد_وس_رينديريد_نوتيبوك` | `voila.handler.VoilaHandler.should_use_rendered_notebook` | دالة |
| `فويلا_هاندلير_فويلا_هاندلير_ينيتياليز` | `voila.handler.VoilaHandler.initialize` | دالة |
| `فويلا_وتيلس_ENV_فاريابل` | `voila.utils.ENV_VARIABLE` | دالة |
| `فويلا_وتيلس_إنشاء_تضمين_اسيتس_فونكتيونس` | `voila.utils.create_include_assets_functions` | دالة |
| `فويلا_وتيلس_انتظار_فور_ريكويست` | `voila.utils.wait_for_request` | دالة |
| `فويلا_وتيلس_بجوين` | `voila.utils.pjoin` | دالة |
| `فويلا_وتيلس_تضمين_جس` | `voila.utils.include_js` | دالة |
| `فويلا_وتيلس_تضمين_كس` | `voila.utils.include_css` | دالة |
| `فويلا_وتيلس_تضمين_لاب_ثيم` | `voila.utils.include_lab_theme` | دالة |
| `فويلا_وتيلس_تضمين_ورل` | `voila.utils.include_url` | دالة |
| `فويلا_وتيلس_جلب_باج_إعداد` | `voila.utils.get_page_config` | دالة |
| `فويلا_وتيلس_جلب_بيانات_دير` | `voila.utils.get_data_dir` | دالة |
| `فويلا_وتيلس_جلب_سيرفير_روت_دير` | `voila.utils.get_server_root_dir` | دالة |
| `فويلا_وتيلس_جلب_فويلا_لابيكستينسيونس_مسار` | `voila.utils.get_voila_labextensions_path` | دالة |
| `فويلا_وتيلس_جلب_كويري_نص` | `voila.utils.get_query_string` | دالة |
| `فويلا_وتيلس_صفّي_يكستينسيون` | `voila.utils.filter_extension` | دالة |
| `فويلا_وتيلس_ماك_ورل` | `voila.utils.make_url` | دالة |
| `فويلا_وتيلس_ميب_ينجيكت_ويدجيتس_ماناجير_يكستينسيون` | `voila.utils.maybe_inject_widgets_manager_extension` | دالة |
| `فويلا_وتيلس_نص_ينوم` | `voila.utils.StringEnum` | دالة |
| `فويلا_يكسبورتير_فويلا_ماركدون_رينديرير` | `voila.exporter.VoilaMarkdownRenderer` | دالة |
| `فويلا_يكسبورتير_فويلا_ماركدون_رينديرير_يماج` | `voila.exporter.VoilaMarkdownRenderer.image` | دالة |
| `فويلا_يكسبورتير_فويلا_يكسبورتير` | `voila.exporter.VoilaExporter` | دالة |
| `فويلا_يكسبورتير_فويلا_يكسبورتير_افتراضي_تيمبلات_ملف` | `voila.exporter.VoilaExporter.default_template_file` | دالة |
| `فويلا_يكسبورتير_فويلا_يكسبورتير_جلب_تيمبلات_باثس` | `voila.exporter.VoilaExporter.get_template_paths` | دالة |
| `فويلا_يكسبورتير_فويلا_يكسبورتير_جينيرات_فروم_نوتيبوك_نود` | `voila.exporter.VoilaExporter.generate_from_notebook_node` | دالة |
| `فويلا_يكسبورتير_فويلا_يكسبورتير_ستاتيك_ورل` | `voila.exporter.VoilaExporter.static_url` | دالة |
| `فويلا_يكسبورتير_فويلا_يكسبورتير_ماركدون_2_هتمل` | `voila.exporter.VoilaExporter.markdown2html` | دالة |
| `فويلا_يكسيكوت_ستريب_كود_سيل_وارنينجس` | `voila.execute.strip_code_cell_warnings` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور` | `voila.execute.VoilaExecutor` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور_ستريب_كود_سيل_يرورس` | `voila.execute.VoilaExecutor.strip_code_cell_errors` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور_ستريب_نوتيبوك_يرورس` | `voila.execute.VoilaExecutor.strip_notebook_errors` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور_شاولد_ستريب_خطأ` | `voila.execute.VoilaExecutor.should_strip_error` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور_شو_كود_سيل_مهلة` | `voila.execute.VoilaExecutor.show_code_cell_timeout` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور_يكسيكوت` | `voila.execute.VoilaExecutor.execute` | دالة |
| `فويلا_يكسيكوت_فويلا_يكسيكوتور_يكسيكوت_سيل` | `voila.execute.VoilaExecutor.execute_cell` | دالة |
| `فويلا_يكسيكوت_يكسيكوتينب` | `voila.execute.executenb` | دالة |
| `فويلا_اب_ROOT` | `voila.app.ROOT` | ثابت |
| `فويلا_اب_افتراضي_ستاتيك_FILES_PATH` | `voila.app.DEFAULT_STATIC_FILES_PATH` | ثابت |
| `فويلا_اب_جوبيتير_سيرفير_2` | `voila.app.JUPYTER_SERVER_2` | ثابت |
| `فويلا_اب_ستاتيك_ROOT` | `voila.app.STATIC_ROOT` | ثابت |
| `فويلا_باثس_DEV_MODE` | `voila.paths.DEV_MODE` | ثابت |
| `فويلا_باثس_ROOT` | `voila.paths.ROOT` | ثابت |
| `فويلا_باثس_ستاتيك_ROOT` | `voila.paths.STATIC_ROOT` | ثابت |
| `فويلا_سيرفير_يكستينسيون_ROOT` | `voila.server_extension.ROOT` | ثابت |
| `فويلا_سيرفير_يكستينسيون_جوبيتير_سيرفير_2` | `voila.server_extension.JUPYTER_SERVER_2` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_PATH_INFO` | `voila.utils.ENV_VARIABLE.PATH_INFO` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_QUERY_نص` | `voila.utils.ENV_VARIABLE.QUERY_STRING` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_APP_IP` | `voila.utils.ENV_VARIABLE.VOILA_APP_IP` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_APP_PORT` | `voila.utils.ENV_VARIABLE.VOILA_APP_PORT` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_BASE_URL` | `voila.utils.ENV_VARIABLE.VOILA_BASE_URL` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_WS_BASE_URL` | `voila.utils.ENV_VARIABLE.VOILA_WS_BASE_URL` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_WS_بروتوكول` | `voila.utils.ENV_VARIABLE.VOILA_WS_PROTOCOL` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_بريهيت` | `voila.utils.ENV_VARIABLE.VOILA_PREHEAT` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_ريكويست_URL` | `voila.utils.ENV_VARIABLE.VOILA_REQUEST_URL` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_سيرفير_URL` | `voila.utils.ENV_VARIABLE.VOILA_SERVER_URL` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_VOILA_كيرنيل_ID` | `voila.utils.ENV_VARIABLE.VOILA_KERNEL_ID` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_سكريبت_NAME` | `voila.utils.ENV_VARIABLE.SCRIPT_NAME` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_سيرفير_NAME` | `voila.utils.ENV_VARIABLE.SERVER_NAME` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_سيرفير_PORT` | `voila.utils.ENV_VARIABLE.SERVER_PORT` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_سيرفير_بروتوكول` | `voila.utils.ENV_VARIABLE.SERVER_PROTOCOL` | ثابت |
| `فويلا_وتيلس_ENV_فاريابل_سيرفير_سوفتوار` | `voila.utils.ENV_VARIABLE.SERVER_SOFTWARE` | ثابت |
| `فويلا_يكسبورتير_NB_كونفيرت_760` | `voila.exporter.NB_CONVERT_760` | ثابت |
| `فويلا_يكسبورتير_ميستون_V3` | `voila.exporter.MISTUNE_V3` | ثابت |
