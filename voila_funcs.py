"""مولّد تلقائياً — مكتبة voila لـ APL.

مكتبة voila للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية voila، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VOILA_FUNCS = {
    "فويلا_اب_فويلا": "voila.app.Voila",
    "فويلا_اب_فويلا_إيقاف": "voila.app.Voila.stop",
    "فويلا_اب_فويلا_بدء": "voila.app.Voila.start",
    "فويلا_اب_فويلا_سيتوب_تيمبلات_ديرس": "voila.app.Voila.setup_template_dirs",
    "فويلا_اب_فويلا_عشوائي_بورتس": "voila.app.Voila.random_ports",
    "فويلا_اب_فويلا_لاونتش_بروسير": "voila.app.Voila.launch_browser",
    "فويلا_اب_فويلا_ليستين": "voila.app.Voila.listen",
    "فويلا_اب_فويلا_ينيت_سيتينجس": "voila.app.Voila.init_settings",
    "فويلا_اب_فويلا_ينيت_هاندليرس": "voila.app.Voila.init_handlers",
    "فويلا_اب_فويلا_ينيتياليز": "voila.app.Voila.initialize",
    "فويلا_باثس_كوليكت_باثس": "voila.paths.collect_paths",
    "فويلا_باثس_كوليكت_تيمبلات_باثس": "voila.paths.collect_template_paths",
    "فويلا_باثس_كوليكت_ستاتيك_باثس": "voila.paths.collect_static_paths",
    "فويلا_تريهاندلير_فويلا_تري_هاندلير": "voila.treehandler.VoilaTreeHandler",
    "فويلا_تريهاندلير_فويلا_تري_هاندلير_جلب_تيمبلات": "voila.treehandler.VoilaTreeHandler.get_template",
    "فويلا_تريهاندلير_فويلا_تري_هاندلير_جينيرات_باج_تيتل": "voila.treehandler.VoilaTreeHandler.generate_page_title",
    "فويلا_تريهاندلير_فويلا_تري_هاندلير_جينيرات_بريدكرومبس": "voila.treehandler.VoilaTreeHandler.generate_breadcrumbs",
    "فويلا_تريهاندلير_فويلا_تري_هاندلير_فاليدات_ثيم": "voila.treehandler.VoilaTreeHandler.validate_theme",
    "فويلا_تريهاندلير_فويلا_تري_هاندلير_ينيتياليز": "voila.treehandler.VoilaTreeHandler.initialize",
    "فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير": "voila.request_info_handler.RequestInfoSocketHandler",
    "فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير_افتح": "voila.request_info_handler.RequestInfoSocketHandler.open",
    "فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير_سيند_وبداتيس": "voila.request_info_handler.RequestInfoSocketHandler.send_updates",
    "فويلا_ريكويست_معلومات_هاندلير_ريكويست_معلومات_سوكيت_هاندلير_عند_أغلق": "voila.request_info_handler.RequestInfoSocketHandler.on_close",
    "فويلا_ستاتيك_ملف_هاندلير_الو_قائمة_ملف_هاندلير": "voila.static_file_handler.AllowListFileHandler",
    "فويلا_ستاتيك_ملف_هاندلير_الو_قائمة_ملف_هاندلير_جلب_ابسولوت_مسار": "voila.static_file_handler.AllowListFileHandler.get_absolute_path",
    "فويلا_ستاتيك_ملف_هاندلير_الو_قائمة_ملف_هاندلير_ينيتياليز": "voila.static_file_handler.AllowListFileHandler.initialize",
    "فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير": "voila.static_file_handler.TemplateStaticFileHandler",
    "فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_بارس_ورل_مسار": "voila.static_file_handler.TemplateStaticFileHandler.parse_url_path",
    "فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_جلب_ابسولوت_مسار": "voila.static_file_handler.TemplateStaticFileHandler.get_absolute_path",
    "فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_فاليدات_ابسولوت_مسار": "voila.static_file_handler.TemplateStaticFileHandler.validate_absolute_path",
    "فويلا_ستاتيك_ملف_هاندلير_تيمبلات_ستاتيك_ملف_هاندلير_ينيتياليز": "voila.static_file_handler.TemplateStaticFileHandler.initialize",
    "فويلا_ستاتيك_ملف_هاندلير_مولتي_ستاتيك_ملف_هاندلير": "voila.static_file_handler.MultiStaticFileHandler",
    "فويلا_ستاتيك_ملف_هاندلير_مولتي_ستاتيك_ملف_هاندلير_جلب_ابسولوت_مسار": "voila.static_file_handler.MultiStaticFileHandler.get_absolute_path",
    "فويلا_ستاتيك_ملف_هاندلير_مولتي_ستاتيك_ملف_هاندلير_ينيتياليز": "voila.static_file_handler.MultiStaticFileHandler.initialize",
    "فويلا_سيرفير_يكستينسيون_حمّل_إعداد_ملف": "voila.server_extension.load_config_file",
    "فويلا_شوتدون_كيرنيل_هاندلير_فويلا_شوتدون_كيرنيل_هاندلير": "voila.shutdown_kernel_handler.VoilaShutdownKernelHandler",
    "فويلا_شوتدون_كيرنيل_هاندلير_فويلا_شوتدون_كيرنيل_هاندلير_بوست": "voila.shutdown_kernel_handler.VoilaShutdownKernelHandler.post",
    "فويلا_فويلا_كيرنيل_ماناجير_انتظار_قبل": "voila.voila_kernel_manager.wait_before",
    "فويلا_فويلا_كيرنيل_ماناجير_فويلا_كيرنيل_ماناجير_فاكتوري": "voila.voila_kernel_manager.voila_kernel_manager_factory",
    "فويلا_فويلا_يدينتيتي_بروفيدير_فويلا_لوجين_هاندلير": "voila.voila_identity_provider.VoilaLoginHandler",
    "فويلا_فويلا_يدينتيتي_بروفيدير_فويلا_لوجين_هاندلير_ستاتيك_ورل": "voila.voila_identity_provider.VoilaLoginHandler.static_url",
    "فويلا_فويلا_يدينتيتي_بروفيدير_فويلا_يدينتيتي_بروفيدير": "voila.voila_identity_provider.VoilaIdentityProvider",
    "فويلا_كونفيجوراتيون_فويلا_كونفيجوراتيون": "voila.configuration.VoilaConfiguration",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير": "voila.notebook_renderer.NotebookRenderer",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_إنشاء_نوتيبوك": "voila.notebook_renderer.NotebookRenderer.create_notebook",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جد_كيرنيل_اسم_فور_لانجواج": "voila.notebook_renderer.NotebookRenderer.find_kernel_name_for_language",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جينيرات_كونتينت_جينيراتور": "voila.notebook_renderer.NotebookRenderer.generate_content_generator",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جينيرات_كونتينت_نص": "voila.notebook_renderer.NotebookRenderer.generate_content_str",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_جينيرات_كونتينت_هيبريد": "voila.notebook_renderer.NotebookRenderer.generate_content_hybrid",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_حمّل_نوتيبوك": "voila.notebook_renderer.NotebookRenderer.load_notebook",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_فيكس_نوتيبوك": "voila.notebook_renderer.NotebookRenderer.fix_notebook",
    "فويلا_نوتيبوك_رينديرير_نوتيبوك_رينديرير_ينيتياليز": "voila.notebook_renderer.NotebookRenderer.initialize",
    "فويلا_هاندلير_أساس_فويلا_هاندلير": "voila.handler.BaseVoilaHandler",
    "فويلا_هاندلير_أساس_فويلا_هاندلير_جلب_تيمبلات": "voila.handler.BaseVoilaHandler.get_template",
    "فويلا_هاندلير_أساس_فويلا_هاندلير_ريندير_تيمبلات": "voila.handler.BaseVoilaHandler.render_template",
    "فويلا_هاندلير_أساس_فويلا_هاندلير_ينيتياليز": "voila.handler.BaseVoilaHandler.initialize",
    "فويلا_هاندلير_فويلا_هاندلير": "voila.handler.VoilaHandler",
    "فويلا_هاندلير_فويلا_هاندلير_جلب_جينيراتور": "voila.handler.VoilaHandler.get_generator",
    "فويلا_هاندلير_فويلا_هاندلير_ريديريكت_إلى_ملف": "voila.handler.VoilaHandler.redirect_to_file",
    "فويلا_هاندلير_فويلا_هاندلير_شاولد_وس_رينديريد_نوتيبوك": "voila.handler.VoilaHandler.should_use_rendered_notebook",
    "فويلا_هاندلير_فويلا_هاندلير_ينيتياليز": "voila.handler.VoilaHandler.initialize",
    "فويلا_وتيلس_ENV_فاريابل": "voila.utils.ENV_VARIABLE",
    "فويلا_وتيلس_إنشاء_تضمين_اسيتس_فونكتيونس": "voila.utils.create_include_assets_functions",
    "فويلا_وتيلس_انتظار_فور_ريكويست": "voila.utils.wait_for_request",
    "فويلا_وتيلس_بجوين": "voila.utils.pjoin",
    "فويلا_وتيلس_تضمين_جس": "voila.utils.include_js",
    "فويلا_وتيلس_تضمين_كس": "voila.utils.include_css",
    "فويلا_وتيلس_تضمين_لاب_ثيم": "voila.utils.include_lab_theme",
    "فويلا_وتيلس_تضمين_ورل": "voila.utils.include_url",
    "فويلا_وتيلس_جلب_باج_إعداد": "voila.utils.get_page_config",
    "فويلا_وتيلس_جلب_بيانات_دير": "voila.utils.get_data_dir",
    "فويلا_وتيلس_جلب_سيرفير_روت_دير": "voila.utils.get_server_root_dir",
    "فويلا_وتيلس_جلب_فويلا_لابيكستينسيونس_مسار": "voila.utils.get_voila_labextensions_path",
    "فويلا_وتيلس_جلب_كويري_نص": "voila.utils.get_query_string",
    "فويلا_وتيلس_صفّي_يكستينسيون": "voila.utils.filter_extension",
    "فويلا_وتيلس_ماك_ورل": "voila.utils.make_url",
    "فويلا_وتيلس_ميب_ينجيكت_ويدجيتس_ماناجير_يكستينسيون": "voila.utils.maybe_inject_widgets_manager_extension",
    "فويلا_وتيلس_نص_ينوم": "voila.utils.StringEnum",
    "فويلا_يكسبورتير_فويلا_ماركدون_رينديرير": "voila.exporter.VoilaMarkdownRenderer",
    "فويلا_يكسبورتير_فويلا_ماركدون_رينديرير_يماج": "voila.exporter.VoilaMarkdownRenderer.image",
    "فويلا_يكسبورتير_فويلا_يكسبورتير": "voila.exporter.VoilaExporter",
    "فويلا_يكسبورتير_فويلا_يكسبورتير_افتراضي_تيمبلات_ملف": "voila.exporter.VoilaExporter.default_template_file",
    "فويلا_يكسبورتير_فويلا_يكسبورتير_جلب_تيمبلات_باثس": "voila.exporter.VoilaExporter.get_template_paths",
    "فويلا_يكسبورتير_فويلا_يكسبورتير_جينيرات_فروم_نوتيبوك_نود": "voila.exporter.VoilaExporter.generate_from_notebook_node",
    "فويلا_يكسبورتير_فويلا_يكسبورتير_ستاتيك_ورل": "voila.exporter.VoilaExporter.static_url",
    "فويلا_يكسبورتير_فويلا_يكسبورتير_ماركدون_2_هتمل": "voila.exporter.VoilaExporter.markdown2html",
    "فويلا_يكسيكوت_ستريب_كود_سيل_وارنينجس": "voila.execute.strip_code_cell_warnings",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور": "voila.execute.VoilaExecutor",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور_ستريب_كود_سيل_يرورس": "voila.execute.VoilaExecutor.strip_code_cell_errors",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور_ستريب_نوتيبوك_يرورس": "voila.execute.VoilaExecutor.strip_notebook_errors",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور_شاولد_ستريب_خطأ": "voila.execute.VoilaExecutor.should_strip_error",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور_شو_كود_سيل_مهلة": "voila.execute.VoilaExecutor.show_code_cell_timeout",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور_يكسيكوت": "voila.execute.VoilaExecutor.execute",
    "فويلا_يكسيكوت_فويلا_يكسيكوتور_يكسيكوت_سيل": "voila.execute.VoilaExecutor.execute_cell",
    "فويلا_يكسيكوت_يكسيكوتينب": "voila.execute.executenb",
}

VOILA_CONSTS = {
    "فويلا_اب_ROOT": "voila.app.ROOT",
    "فويلا_اب_افتراضي_ستاتيك_FILES_PATH": "voila.app.DEFAULT_STATIC_FILES_PATH",
    "فويلا_اب_جوبيتير_سيرفير_2": "voila.app.JUPYTER_SERVER_2",
    "فويلا_اب_ستاتيك_ROOT": "voila.app.STATIC_ROOT",
    "فويلا_باثس_DEV_MODE": "voila.paths.DEV_MODE",
    "فويلا_باثس_ROOT": "voila.paths.ROOT",
    "فويلا_باثس_ستاتيك_ROOT": "voila.paths.STATIC_ROOT",
    "فويلا_سيرفير_يكستينسيون_ROOT": "voila.server_extension.ROOT",
    "فويلا_سيرفير_يكستينسيون_جوبيتير_سيرفير_2": "voila.server_extension.JUPYTER_SERVER_2",
    "فويلا_وتيلس_ENV_فاريابل_PATH_INFO": "voila.utils.ENV_VARIABLE.PATH_INFO",
    "فويلا_وتيلس_ENV_فاريابل_QUERY_نص": "voila.utils.ENV_VARIABLE.QUERY_STRING",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_APP_IP": "voila.utils.ENV_VARIABLE.VOILA_APP_IP",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_APP_PORT": "voila.utils.ENV_VARIABLE.VOILA_APP_PORT",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_BASE_URL": "voila.utils.ENV_VARIABLE.VOILA_BASE_URL",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_WS_BASE_URL": "voila.utils.ENV_VARIABLE.VOILA_WS_BASE_URL",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_WS_بروتوكول": "voila.utils.ENV_VARIABLE.VOILA_WS_PROTOCOL",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_بريهيت": "voila.utils.ENV_VARIABLE.VOILA_PREHEAT",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_ريكويست_URL": "voila.utils.ENV_VARIABLE.VOILA_REQUEST_URL",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_سيرفير_URL": "voila.utils.ENV_VARIABLE.VOILA_SERVER_URL",
    "فويلا_وتيلس_ENV_فاريابل_VOILA_كيرنيل_ID": "voila.utils.ENV_VARIABLE.VOILA_KERNEL_ID",
    "فويلا_وتيلس_ENV_فاريابل_سكريبت_NAME": "voila.utils.ENV_VARIABLE.SCRIPT_NAME",
    "فويلا_وتيلس_ENV_فاريابل_سيرفير_NAME": "voila.utils.ENV_VARIABLE.SERVER_NAME",
    "فويلا_وتيلس_ENV_فاريابل_سيرفير_PORT": "voila.utils.ENV_VARIABLE.SERVER_PORT",
    "فويلا_وتيلس_ENV_فاريابل_سيرفير_بروتوكول": "voila.utils.ENV_VARIABLE.SERVER_PROTOCOL",
    "فويلا_وتيلس_ENV_فاريابل_سيرفير_سوفتوار": "voila.utils.ENV_VARIABLE.SERVER_SOFTWARE",
    "فويلا_يكسبورتير_NB_كونفيرت_760": "voila.exporter.NB_CONVERT_760",
    "فويلا_يكسبورتير_ميستون_V3": "voila.exporter.MISTUNE_V3",
}

IMPORT_MODULES = ['voila', 'voila.app', 'voila.configuration', 'voila.execute', 'voila.exporter', 'voila.handler', 'voila.notebook_renderer', 'voila.paths', 'voila.request_info_handler', 'voila.server_extension', 'voila.shutdown_kernel_handler', 'voila.static_file_handler', 'voila.treehandler', 'voila.utils', 'voila.voila_identity_provider', 'voila.voila_kernel_manager']
IMPORT_CHECK = r"(?<![\w.])(?:voila)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VOILA_HELP = [
    "# voila - مكتبة voila للغة APL",
]

_VOILA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _voila_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VOILA_CONSTS:
        return VOILA_CONSTS[word]
    if word in VOILA_FUNCS:
        return VOILA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VOILA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VOILA_TOKEN.sub(_voila_replace, text)
