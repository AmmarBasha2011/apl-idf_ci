"""مولّد تلقائياً — مكتبة idf_ci لـ APL.

مكتبة idf_ci للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية idf_ci، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IDF_CI_FUNCS = {
    "يدف_سي_بويلد_كوليكت_سكريبتس_إنشاء_تارجيت_معلومات": "idf_ci.build_collect.scripts.create_target_info",
    "يدف_سي_بويلد_كوليكت_سكريبتس_إنشاء_تيست_كاس_معلومات": "idf_ci.build_collect.scripts.create_test_case_info",
    "يدف_سي_بويلد_كوليكت_سكريبتس_إنشاء_تيست_كاس_ميسينج_اب_معلومات": "idf_ci.build_collect.scripts.create_test_case_missing_app_info",
    "يدف_سي_بويلد_كوليكت_سكريبتس_بروسيس_ابس": "idf_ci.build_collect.scripts.process_apps",
    "يدف_سي_بويلد_كوليكت_سكريبتس_بروسيس_ميسينج_ابس": "idf_ci.build_collect.scripts.process_missing_apps",
    "يدف_سي_بويلد_كوليكت_سكريبتس_جلب_هتمل_كونتيكست": "idf_ci.build_collect.scripts.get_html_context",
    "يدف_سي_بويلد_كوليكت_سكريبتس_جمّع_حسب_مسار": "idf_ci.build_collect.scripts.group_by_path",
    "يدف_سي_بويلد_كوليكت_سكريبتس_فورمات_اس_جسون": "idf_ci.build_collect.scripts.format_as_json",
    "يدف_سي_بويلد_كوليكت_سكريبتس_فورمات_اس_هتمل": "idf_ci.build_collect.scripts.format_as_html",
    "يدف_سي_بويلد_كوليكت_سكريبتس_كوليكت_ابس": "idf_ci.build_collect.scripts.collect_apps",
    "يدف_سي_بويلد_كوليكت_سكريبتس_كوليكت_بويلد_ابس": "idf_ci.build_collect.scripts.collect_build_apps",
    "يدف_سي_بويلد_كوليكت_سكريبتس_كوليكت_تيست_ابس": "idf_ci.build_collect.scripts.collect_test_apps",
    "يدف_سي_بويلد_كوليكت_سكريبتس_ماتشيد_روليس": "idf_ci.build_collect.scripts.matched_rules",
    "يدف_سي_بويلد_كوليكت_سكريبتس_نورماليز_مسار": "idf_ci.build_collect.scripts.normalize_path",
    "يدف_سي_بويلد_كوليكت_سكريبتس_يملك_تيمبوراري_رول": "idf_ci.build_collect.scripts.has_temporary_rule",
    "يدف_سي_بويلد_كوليكت_سكريبتس_ينابليد_تيست_تارجيتس": "idf_ci.build_collect.scripts.enabled_test_targets",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس": "idf_ci.build_collect.models.AppStatus",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_معلومات": "idf_ci.build_collect.models.AppInfo",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_معلومات_سيرياليز_بويلد_ستاتوس": "idf_ci.build_collect.models.AppInfo.serialize_build_status",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_مفتاح": "idf_ci.build_collect.models.AppKey",
    "يدف_سي_بويلد_كوليكت_موديلس_بروجيكت_معلومات": "idf_ci.build_collect.models.ProjectInfo",
    "يدف_سي_بويلد_كوليكت_موديلس_سوماري": "idf_ci.build_collect.models.Summary",
    "يدف_سي_بويلد_كوليكت_موديلس_كاس_معلومات": "idf_ci.build_collect.models.CaseInfo",
    "يدف_سي_بويلد_كوليكت_موديلس_كاس_معلومات_سيرياليز": "idf_ci.build_collect.models.CaseInfo.serialize",
    "يدف_سي_بويلد_كوليكت_موديلس_كوليكت_نتيجة": "idf_ci.build_collect.models.CollectResult",
    "يدف_سي_بويلد_كوليكت_موديلس_ميسينج_اب_معلومات": "idf_ci.build_collect.models.MissingAppInfo",
    "يدف_سي_سكريبتس_بروسيسيد_ارجس": "idf_ci.scripts.ProcessedArgs",
    "يدف_سي_سكريبتس_بريبروسيس_ارجس": "idf_ci.scripts.preprocess_args",
    "يدف_سي_سكريبتس_بويلد": "idf_ci.scripts.build",
    "يدف_سي_سكريبتس_جلب_كل_ابس": "idf_ci.scripts.get_all_apps",
    "يدف_سي_سيتينجس_S_3_ارتيفاكت_إعداد": "idf_ci.settings.S3ArtifactConfig",
    "يدف_سي_سيتينجس_أساس_سيتينجس": "idf_ci.settings.BaseSettings",
    "يدف_سي_سيتينجس_ارتيفاكت_سيتينجس": "idf_ci.settings.ArtifactSettings",
    "يدف_سي_سيتينجس_ارتيفاكت_سيتينجس_S_3": "idf_ci.settings.ArtifactSettingsS3",
    "يدف_سي_سيتينجس_ارتيفاكت_سيتينجس_ميجرات_ليجاسي_ناتيف_ارتيفاكت_مفاتيح": "idf_ci.settings.ArtifactSettings.migrate_legacy_native_artifact_keys",
    "يدف_سي_سيتينجس_ارتيفاكت_سيتينجس_ناتيف": "idf_ci.settings.ArtifactSettingsNative",
    "يدف_سي_سيتينجس_ارتيفاكت_ناميسباك": "idf_ci.settings.artifact_namespace",
    "يدف_سي_سيتينجس_بويلد_بيبيلين_سيتينجس": "idf_ci.settings.BuildPipelineSettings",
    "يدف_سي_سيتينجس_بيك_تومل_ملف": "idf_ci.settings.pick_toml_file",
    "يدف_سي_سيتينجس_تولتشين_فيلينام": "idf_ci.settings.toolchain_filename",
    "يدف_سي_سيتينجس_تومل_إعداد_سيتينجس_ساورك": "idf_ci.settings.TomlConfigSettingsSource",
    "يدف_سي_سيتينجس_تيست_بيبيلين_سيتينجس": "idf_ci.settings.TestPipelineSettings",
    "يدف_سي_سيتينجس_جلب_سي_سيتينجس": "idf_ci.settings.get_ci_settings",
    "يدف_سي_سيتينجس_جيتلاب_سيتينجس": "idf_ci.settings.GitlabSettings",
    "يدف_سي_سيتينجس_جيتلاب_سيتينجس_فاليدات_تولتشينس": "idf_ci.settings.GitlabSettings.validate_toolchains",
    "يدف_سي_سيتينجس_ديبريكاتيد_إعداد_وارنينج": "idf_ci.settings.DeprecatedConfigWarning",
    "يدف_سي_سيتينجس_سوفيكس_فيلينام": "idf_ci.settings.suffix_filename",
    "يدف_سي_سيتينجس_سي_سيتينجس": "idf_ci.settings.CiSettings",
    "يدف_سي_سيتينجس_سي_سيتينجس_اقرأ_ابس_فروم_فيليباتيرنس": "idf_ci.settings.CiSettings.read_apps_from_filepatterns",
    "يدف_سي_سيتينجس_سي_سيتينجس_اقرأ_ابس_فروم_فيليس": "idf_ci.settings.CiSettings.read_apps_from_files",
    "يدف_سي_سيتينجس_سي_سيتينجس_جلب_بويلت_ابس_قائمة": "idf_ci.settings.CiSettings.get_built_apps_list",
    "يدف_سي_سيتينجس_سي_سيتينجس_جلب_موديفيد_كومبونينتس": "idf_ci.settings.CiSettings.get_modified_components",
    "يدف_سي_سيتينجس_سي_سيتينجس_سيتينجس_كوستوميس_ساورسيس": "idf_ci.settings.CiSettings.settings_customise_sources",
    "يدف_سي_سيتينجس_سي_سيتينجس_موديل_بوست_ينيت": "idf_ci.settings.CiSettings.model_post_init",
    "يدف_سي_سيتينجس_كلي_وفيريديس_سيتينجس_ساورك": "idf_ci.settings.CliOverridesSettingsSource",
    "يدف_سي_فيلتيرس_كومبونينت_تارجيتس_اطوِ_فولديرس": "idf_ci.filters.component_targets.collapse_folders",
    "يدف_سي_فيلتيرس_كومبونينت_تارجيتس_تارجيتس_فور_فولديرس": "idf_ci.filters.component_targets.targets_for_folders",
    "يدف_سي_فيلتيرس_كومبونينت_تارجيتس_شاولد_سكيب_بويلد_فور_كومبونينتس": "idf_ci.filters.component_targets.should_skip_build_for_components",
    "يدف_سي_فيلتيرس_كومبونينت_تارجيتس_فولدير_فور_مسار": "idf_ci.filters.component_targets.folder_for_path",
    "يدف_سي_فيلتيرس_كومبونينت_تارجيتس_كومبينيد_تارجيتس_فور_كومبونينتس": "idf_ci.filters.component_targets.combined_targets_for_components",
    "يدف_سي_فيلتيرس_كومبونينت_تارجيتس_يكستراكت_تارجيتس": "idf_ci.filters.component_targets.extract_targets",
    "يدف_سي_كلي_إعداد_جمّع_ارجومينت_إعداد_مفتاح": "idf_ci.cli.config_group.argument_config_key",
    "يدف_سي_كلي_جيتلاب_جمّع_خيار_ارتيفاكت_نوع": "idf_ci.cli.gitlab_group.option_artifact_type",
    "يدف_سي_كلي_جيتلاب_جمّع_فاليدات_ارتيفاكت_نوع": "idf_ci.cli.gitlab_group.validate_artifact_type",
    "يدف_سي_وتيلس_إلى_قائمة": "idf_ci.utils.to_list",
    "يدف_سي_وتيلس_احذف_سوبفولديرس": "idf_ci.utils.remove_subfolders",
    "يدف_سي_وتيلس_جلب_كورينت_برانتش": "idf_ci.utils.get_current_branch",
    "يدف_سي_وتيلس_سيتوب_تسجيل": "idf_ci.utils.setup_logging",
    "يدف_سي_يدف_بيتيست_بلوجين_بيتيست_ادوبتيون": "idf_ci.idf_pytest.plugin.pytest_addoption",
    "يدف_سي_يدف_بيتيست_بلوجين_بيتيست_كونفيجور": "idf_ci.idf_pytest.plugin.pytest_configure",
    "يدف_سي_يدف_بيتيست_بلوجين_بيتيست_ونكونفيجور": "idf_ci.idf_pytest.plugin.pytest_unconfigure",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين": "idf_ci.idf_pytest.plugin.IdfPytestPlugin",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_إعداد": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.config",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_بويلد_دير": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.build_dir",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_بيتيست_بيكوليكت_ماكيمودول": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.pytest_pycollect_makemodule",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_بيتيست_جينيرات_تيستس": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.pytest_generate_tests",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_بيتيست_ريبورت_كوليكتيونفينيش": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.pytest_report_collectionfinish",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.pytest_collection_modifyitems",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_تارجيت": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.target",
    "يدف_سي_يدف_بيتيست_بلوجين_يدف_بيتيست_بلوجين_جلب_كاس_حسب_عنصر": "idf_ci.idf_pytest.plugin.IdfPytestPlugin.get_case_by_item",
    "يدف_سي_يدف_بيتيست_سكريبتس_جلب_بيتيست_كاسيس": "idf_ci.idf_pytest.scripts.get_pytest_cases",
    "يدف_سي_يدف_بيتيست_ماركيرس_بارس_ديسابل_تيست_ماركير": "idf_ci.idf_pytest.markers.parse_disable_test_marker",
    "يدف_سي_يدف_بيتيست_ماركيرس_ديسابل_تيست_خطأ": "idf_ci.idf_pytest.markers.DisableTestError",
    "يدف_سي_يدف_بيتيست_ماركيرس_ديسابل_تيست_رول": "idf_ci.idf_pytest.markers.DisableTestRule",
    "يدف_سي_يدف_بيتيست_ماركيرس_ديسابل_تيست_رول_مطابقات": "idf_ci.idf_pytest.markers.DisableTestRule.matches",
    "يدف_سي_يدف_بيتيست_موديلس_بيتيست_اب": "idf_ci.idf_pytest.models.PytestApp",
    "يدف_سي_يدف_بيتيست_موديلس_بيتيست_كاس": "idf_ci.idf_pytest.models.PytestCase",
    "يدف_سي_يدف_بيتيست_موديلس_بيتيست_كاس_جلب_بارام": "idf_ci.idf_pytest.models.PytestCase.get_param",
    "يدف_سي_يدف_بيتيست_موديلس_بيتيست_كاس_جلب_سكيب_ريسون_يف_نوت_بويلت": "idf_ci.idf_pytest.models.PytestCase.get_skip_reason_if_not_built",
    "يدف_سي_يدف_بيتيست_موديلس_بيتيست_كاس_سكيبيد_تارجيتس": "idf_ci.idf_pytest.models.PytestCase.skipped_targets",
    "يدف_سي_يدف_بيتيست_موديلس_بيتيست_كاس_فروم_عنصر": "idf_ci.idf_pytest.models.PytestCase.from_item",
    "يدف_سي_يدف_بيتيست_موديلس_جلب_يمولاتور_ماركير": "idf_ci.idf_pytest.models.get_emulator_marker",
    "يدف_سي_يدف_بيتيست_موديلس_جمّع_مفتاح": "idf_ci.idf_pytest.models.GroupKey",
    "يدف_سي_يدف_بيتيست_موديلس_جمّع_مفتاح_فروم_كاس": "idf_ci.idf_pytest.models.GroupKey.from_case",
    "يدف_سي_يدف_بيتيست_موديلس_مجمّع_بيتيست_كاسيس": "idf_ci.idf_pytest.models.GroupedPytestCases",
    "يدف_سي_يدف_بيتيست_موديلس_مجمّع_بيتيست_كاسيس_اوتبوت_اس_جيثوب_سي": "idf_ci.idf_pytest.models.GroupedPytestCases.output_as_github_ci",
    "يدف_سي_يدف_بيتيست_موديلس_مجمّع_بيتيست_كاسيس_اوتبوت_اس_نص": "idf_ci.idf_pytest.models.GroupedPytestCases.output_as_string",
    "يدف_سي_يدف_جيتلاب_ابي_S_3_خطأ": "idf_ci.idf_gitlab.api.S3Error",
    "يدف_سي_يدف_جيتلاب_ابي_ارتيفاكت_بارامس": "idf_ci.idf_gitlab.api.ArtifactParams",
    "يدف_سي_يدف_جيتلاب_ابي_ارتيفاكت_خطأ": "idf_ci.idf_gitlab.api.ArtifactError",
    "يدف_سي_يدف_جيتلاب_ابي_ارتيفاكت_ماناجير": "idf_ci.idf_gitlab.api.ArtifactManager",
    "يدف_سي_يدف_جيتلاب_ابي_ارتيفاكت_ماناجير_جينيرات_بريسيجنيد_جسون": "idf_ci.idf_gitlab.api.ArtifactManager.generate_presigned_json",
    "يدف_سي_يدف_جيتلاب_ابي_ارتيفاكت_ماناجير_دونلود_ارتيفاكتس": "idf_ci.idf_gitlab.api.ArtifactManager.download_artifacts",
    "يدف_سي_يدف_جيتلاب_ابي_ارتيفاكت_ماناجير_وبلود_ارتيفاكتس": "idf_ci.idf_gitlab.api.ArtifactManager.upload_artifacts",
    "يدف_سي_يدف_جيتلاب_ابي_بريسيجنيد_ورل_خطأ": "idf_ci.idf_gitlab.api.PresignedUrlError",
    "يدف_سي_يدف_جيتلاب_ابي_يكسيكوت_كونكورينت_تاسكس": "idf_ci.idf_gitlab.api.execute_concurrent_tasks",
    "يدف_سي_يدف_جيتلاب_بيبيلين_بويلد_تشيلد_بيبيلين": "idf_ci.idf_gitlab.pipeline.build_child_pipeline",
    "يدف_سي_يدف_جيتلاب_بيبيلين_تيست_تشيلد_بيبيلين": "idf_ci.idf_gitlab.pipeline.test_child_pipeline",
    "يدف_سي_يدف_جيتلاب_بيبيلين_ضبط_ينف": "idf_ci.idf_gitlab.pipeline.set_env",
    "يدف_سي_يدف_جيتلاب_بيبيلين_فرّغ_ابس_إلى_تكست": "idf_ci.idf_gitlab.pipeline.dump_apps_to_txt",
    "يدف_سي_يدف_جيتلاب_سكريبتس_بيبيلين_فاريابليس": "idf_ci.idf_gitlab.scripts.pipeline_variables",
    "يدف_سي_ينفس_جلب_ينف_فارس": "idf_ci.envs.get_env_vars",
    "يدف_سي_ينفس_جيتلاب_ينف_فارس": "idf_ci.envs.GitlabEnvVars",
    "يدف_سي_ينفس_جيتلاب_ينف_فارس_موديل_بوست_ينيت": "idf_ci.envs.GitlabEnvVars.model_post_init",
}

IDF_CI_CONSTS = {
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_ديسابليد": "idf_ci.build_collect.models.AppStatus.DISABLED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_ديسابليد_AND_TESTS_MIXED": "idf_ci.build_collect.models.AppStatus.DISABLED_AND_TESTS_MIXED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_ديسابليد_AND_TESTS_سكيبيد": "idf_ci.build_collect.models.AppStatus.DISABLED_AND_TESTS_SKIPPED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_ديسابليد_AND_TESTS_ينابليد": "idf_ci.build_collect.models.AppStatus.DISABLED_AND_TESTS_ENABLED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_شاولد_BE_BUILT": "idf_ci.build_collect.models.AppStatus.SHOULD_BE_BUILT",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_شاولد_BE_BUILT_AND_TESTS_MIXED": "idf_ci.build_collect.models.AppStatus.SHOULD_BE_BUILT_AND_TESTS_MIXED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_شاولد_BE_BUILT_AND_TESTS_سكيبيد": "idf_ci.build_collect.models.AppStatus.SHOULD_BE_BUILT_AND_TESTS_SKIPPED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_شاولد_BE_BUILT_AND_TESTS_ينابليد": "idf_ci.build_collect.models.AppStatus.SHOULD_BE_BUILT_AND_TESTS_ENABLED",
    "يدف_سي_بويلد_كوليكت_موديلس_اب_ستاتوس_ونكنون": "idf_ci.build_collect.models.AppStatus.UNKNOWN",
    "يدف_سي_سكريبتس_IDF_CI_افتراضي_تولتشين": "idf_ci.scripts.IDF_CI_DEFAULT_TOOLCHAIN",
    "يدف_سي_سيتينجس_IDF_CI_افتراضي_تولتشين": "idf_ci.settings.IDF_CI_DEFAULT_TOOLCHAIN",
    "يدف_سي_يدف_جيتلاب_بيبيلين_IDF_CI_افتراضي_تولتشين": "idf_ci.idf_gitlab.pipeline.IDF_CI_DEFAULT_TOOLCHAIN",
}

IMPORT_MODULES = ['idf_ci', 'idf_ci.build_collect.models', 'idf_ci.build_collect.scripts', 'idf_ci.cli.config_group', 'idf_ci.cli.gitlab_group', 'idf_ci.envs', 'idf_ci.filters.component_targets', 'idf_ci.idf_gitlab.api', 'idf_ci.idf_gitlab.pipeline', 'idf_ci.idf_gitlab.scripts', 'idf_ci.idf_pytest.markers', 'idf_ci.idf_pytest.models', 'idf_ci.idf_pytest.plugin', 'idf_ci.idf_pytest.scripts', 'idf_ci.scripts', 'idf_ci.settings', 'idf_ci.utils']
IMPORT_CHECK = r"(?<![\w.])(?:idf_ci)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IDF_CI_HELP = [
    "# idf_ci - مكتبة idf_ci للغة APL",
]

_IDF_CI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _idf_ci_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IDF_CI_CONSTS:
        return IDF_CI_CONSTS[word]
    if word in IDF_CI_FUNCS:
        return IDF_CI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IDF_CI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IDF_CI_TOKEN.sub(_idf_ci_replace, text)
