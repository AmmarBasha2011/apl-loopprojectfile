"""مولّد تلقائياً — مكتبة loopprojectfile لـ APL.

مكتبة LoopProjectFile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية LoopProjectFile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOOPPROJECTFILE_FUNCS = {
    "لوب_بروجيكت_ملف_بروبابيليتي_موديلس_تشيك_بروبابيليتي_موديل_فاليد": "LoopProjectFile.ProbabilityModels.CheckProbabilityModelValid",
    "لوب_بروجيكت_ملف_بروجيكتفيل_بروجيكت_ملف": "LoopProjectFile.projectfile.ProjectFile",
    "لوب_بروجيكت_ملف_بروجيكتفيل_بروجيكت_ملف_جديد": "LoopProjectFile.projectfile.ProjectFile.new",
    "لوب_بروجيكت_ملف_بروجيكتفيل_بروجيكت_ملف_هل_فاليد": "LoopProjectFile.projectfile.ProjectFile.is_valid",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_إنشاء_دريلهول_جمّع": "LoopProjectFile.DataCollection.CreateDrillholeGroup",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_إنشاء_وبسيرفاتيون_جمّع": "LoopProjectFile.DataCollection.CreateObservationGroup",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_تشيك_بيانات_كوليكتيون_فاليد": "LoopProjectFile.DataCollection.CheckDataCollectionValid",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_بيانات_كوليكتيون_جمّع": "LoopProjectFile.DataCollection.GetDataCollectionGroup",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_دريلهول_بروبيرتيس": "LoopProjectFile.DataCollection.GetDrillholeProperties",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_دريلهول_بيانات": "LoopProjectFile.DataCollection.GetDrillholeData",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_دريلهول_سورفيس": "LoopProjectFile.DataCollection.GetDrillholeSurveys",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_دريلهول_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetDrillholeObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_دريلهوليس_جمّع": "LoopProjectFile.DataCollection.GetDrillholesGroup",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_ديسكونتينويتي_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetDiscontinuityObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_راو_ساورك_بيانات": "LoopProjectFile.DataCollection.GetRawSourceData",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_ساورسيس": "LoopProjectFile.DataCollection.GetSources",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_ستراتيجرافيك_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetStratigraphicObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_فاولت_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetFaultObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_فولد_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetFoldObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_فولياتيون_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetFoliationObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_كونتاكتس": "LoopProjectFile.DataCollection.GetContacts",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_كونتاكتس_جمّع": "LoopProjectFile.DataCollection.GetContactsGroup",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_كونفيجوراتيون": "LoopProjectFile.DataCollection.GetConfiguration",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_وبسيرفاتيونس": "LoopProjectFile.DataCollection.GetObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_جلب_وبسيرفاتيونس_جمّع": "LoopProjectFile.DataCollection.GetObservationsGroup",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_افتراضي_راو_ساورك_بيانات": "LoopProjectFile.DataCollection.SetDefaultRawSourceData",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_افتراضي_ساورسيس": "LoopProjectFile.DataCollection.SetDefaultSources",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_افتراضي_كونفيجوراتيون": "LoopProjectFile.DataCollection.SetDefaultConfiguration",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_دريلهول_بروبيرتيس": "LoopProjectFile.DataCollection.SetDrillholeProperties",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_دريلهول_بيانات": "LoopProjectFile.DataCollection.SetDrillholeData",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_دريلهول_سورفيس": "LoopProjectFile.DataCollection.SetDrillholeSurveys",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_دريلهول_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetDrillholeObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_ديسكونتينويتي_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetDiscontinuityObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_راو_ساورك_بيانات": "LoopProjectFile.DataCollection.SetRawSourceData",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_ساورسيس": "LoopProjectFile.DataCollection.SetSources",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_ستراتيجرافيك_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetStratigraphicObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_فاولت_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetFaultObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_فولد_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetFoldObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_فولياتيون_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetFoliationObservations",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_كونتاكتس": "LoopProjectFile.DataCollection.SetContacts",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_كونفيجوراتيون": "LoopProjectFile.DataCollection.SetConfiguration",
    "لوب_بروجيكت_ملف_بيانات_كوليكتيون_ضبط_وبسيرفاتيونس": "LoopProjectFile.DataCollection.SetObservations",
    "لوب_بروجيكت_ملف_تباديل_ابروكس_بيرم": "LoopProjectFile.Permutations.ApproxPerm",
    "لوب_بروجيكت_ملف_تباديل_بيرم": "LoopProjectFile.Permutations.perm",
    "لوب_بروجيكت_ملف_تباديل_تشيك_بروكين_روليس": "LoopProjectFile.Permutations.checkBrokenRules",
    "لوب_بروجيكت_ملف_تباديل_تشيك_بروكين_يفينت_روليس": "LoopProjectFile.Permutations.checkBrokenEventRules",
    "لوب_بروجيكت_ملف_تباديل_كالك_بيرموتاتيون": "LoopProjectFile.Permutations.CalcPermutation",
    "لوب_بروجيكت_ملف_تباديل_يفينت": "LoopProjectFile.Permutations.Event",
    "لوب_بروجيكت_ملف_جيوفيسيكال_موديلس_تشيك_جيوفيسيكال_موديلس_فاليد": "LoopProjectFile.GeophysicalModels.CheckGeophysicalModelsValid",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_تشيك_ستروكتورال_موديلس_فاليد": "LoopProjectFile.StructuralModels.CheckStructuralModelsValid",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_جلب_ستروكتورال_موديل": "LoopProjectFile.StructuralModels.GetStructuralModel",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_جلب_ستروكتورال_موديلس_جمّع": "LoopProjectFile.StructuralModels.GetStructuralModelsGroup",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_جلب_كونفيجوراتيون": "LoopProjectFile.StructuralModels.GetConfiguration",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_ضبط_افتراضي_كونفيجوراتيون": "LoopProjectFile.StructuralModels.SetDefaultConfiguration",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_ضبط_ستروكتورال_موديل": "LoopProjectFile.StructuralModels.SetStructuralModel",
    "لوب_بروجيكت_ملف_ستروكتورال_موديلس_ضبط_كونفيجوراتيون": "LoopProjectFile.StructuralModels.SetConfiguration",
    "لوب_بروجيكت_ملف_فيرسيون_تشيك_فيرسيون_فاليد": "LoopProjectFile.version.CheckVersionValid",
    "لوب_بروجيكت_ملف_فيرسيون_جلب_فيرسيون": "LoopProjectFile.version.GetVersion",
    "لوب_بروجيكت_ملف_فيرسيون_ضبط_فيرسيون": "LoopProjectFile.version.SetVersion",
    "لوب_بروجيكت_ملف_فيرسيون_لوب_فيرسيون": "LoopProjectFile.version.LoopVersion",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_إنشاء_باسيك": "LoopProjectFile.LoopProjectFile.CreateBasic",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_افتح_بروجيكت_ملف": "LoopProjectFile.LoopProjectFile.OpenProjectFile",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_تشيك_فاليد_يليمينتس": "LoopProjectFile.LoopProjectFile.CheckValidElements",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_تشيك_ملف_فاليد": "LoopProjectFile.LoopProjectFile.CheckFileValid",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_تشيك_ملف_هل_لوب_بروجيكت_ملف": "LoopProjectFile.LoopProjectFile.CheckFileIsLoopProjectFile",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_جلب": "LoopProjectFile.LoopProjectFile.Get",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_ضبط": "LoopProjectFile.LoopProjectFile.Set",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_كونفيرت_إلى_بيانات_فرام": "LoopProjectFile.LoopProjectFile.ConvertToDataFrame",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_كونفيرت_بيانات_فرام": "LoopProjectFile.LoopProjectFile.ConvertDataFrame",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_إلى_كسف": "LoopProjectFile.LoopProjectFileUtils.ToCsv",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_جلب_جمّع": "LoopProjectFile.LoopProjectFileUtils.GetGroup",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_طبّق_كولورس_إلى_كونتاكتس": "LoopProjectFile.LoopProjectFileUtils.map_colors_to_contacts",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_فروم_كسف": "LoopProjectFile.LoopProjectFileUtils.FromCsv",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_هاندل_CS_فليست": "LoopProjectFile.LoopProjectFileUtils.handleCSVlist",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_هاندل_لوب_بروجيكت_ملف": "LoopProjectFile.LoopProjectFileUtils.handleLoopProjectFile",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_يليمينت_إلى_داتافرام": "LoopProjectFile.LoopProjectFileUtils.ElementToDataframe",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_يليمينت_إلى_كسف": "LoopProjectFile.LoopProjectFileUtils.ElementToCsv",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_يليمينت_فروم_داتافرام": "LoopProjectFile.LoopProjectFileUtils.ElementFromDataframe",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_وتيلس_يليمينت_فروم_كسف": "LoopProjectFile.LoopProjectFileUtils.ElementFromCsv",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع": "LoopProjectFile.LoopProjectFile.EventRelationshipType",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع": "LoopProjectFile.LoopProjectFile.EventType",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_إنشاء_يفينت_سجل_جمّع": "LoopProjectFile.ExtractedInformation.CreateEventLogGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_تشيك_يكستراكتيد_ينفورماتيون_فاليد": "LoopProjectFile.ExtractedInformation.CheckExtractedInformationValid",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_دريلهول_ديسكريبتيون_جمّع": "LoopProjectFile.ExtractedInformation.GetDrillholeDescriptionGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_دريلهول_سجل": "LoopProjectFile.ExtractedInformation.GetDrillholeLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_ديسكونتينويتي_سجل": "LoopProjectFile.ExtractedInformation.GetDiscontinuityLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_ستراتيجرافيك_ثيكنيس_جمّع": "LoopProjectFile.ExtractedInformation.GetStratigraphicThicknessGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_ستراتيجرافيك_ثيكنيسيس": "LoopProjectFile.ExtractedInformation.GetStratigraphicThicknesses",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_ستراتيجرافيك_سجل": "LoopProjectFile.ExtractedInformation.GetStratigraphicLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_ستراتيجرافيك_ينفورماتيون_جمّع": "LoopProjectFile.ExtractedInformation.GetStratigraphicInformationGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_فاولت_سجل": "LoopProjectFile.ExtractedInformation.GetFaultLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_فولد_سجل": "LoopProjectFile.ExtractedInformation.GetFoldLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_فولياتيون_سجل": "LoopProjectFile.ExtractedInformation.GetFoliationLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_يفينت_ريلاتيونشيبس": "LoopProjectFile.ExtractedInformation.GetEventRelationships",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_يفينت_ريلاتيونشيبس_جمّع": "LoopProjectFile.ExtractedInformation.GetEventRelationshipsGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_يفينت_سجل": "LoopProjectFile.ExtractedInformation.GetEventLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_يفينت_سجل_جمّع": "LoopProjectFile.ExtractedInformation.GetEventLogGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_جلب_يكستراكتيد_ينفورماتيون_جمّع": "LoopProjectFile.ExtractedInformation.GetExtractedInformationGroup",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_دريلهول_سجل": "LoopProjectFile.ExtractedInformation.SetDrillholeLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_ديسكونتينويتي_سجل": "LoopProjectFile.ExtractedInformation.SetDiscontinuityLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_ستراتيجرافيك_ثيكنيسيس": "LoopProjectFile.ExtractedInformation.SetStratigraphicThicknesses",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_ستراتيجرافيك_سجل": "LoopProjectFile.ExtractedInformation.SetStratigraphicLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_فاولت_سجل": "LoopProjectFile.ExtractedInformation.SetFaultLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_فولد_سجل": "LoopProjectFile.ExtractedInformation.SetFoldLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_فولياتيون_سجل": "LoopProjectFile.ExtractedInformation.SetFoliationLog",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_يفينت_ريلاتيونشيبس": "LoopProjectFile.ExtractedInformation.SetEventRelationships",
    "لوب_بروجيكت_ملف_يكستراكتيد_ينفورماتيون_ضبط_يفينت_سجل": "LoopProjectFile.ExtractedInformation.SetEventLog",
    "لوب_بروجيكت_ملف_يكستينتس_تشيك_يكستينتس_فاليد": "LoopProjectFile.Extents.CheckExtentsValid",
    "لوب_بروجيكت_ملف_يكستينتس_جلب_يكستينتس": "LoopProjectFile.Extents.GetExtents",
    "لوب_بروجيكت_ملف_يكستينتس_ضبط_يكستينتس": "LoopProjectFile.Extents.SetExtents",
}

LOOPPROJECTFILE_CONSTS = {
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع_FAULT_FAULT_ABUT": "LoopProjectFile.LoopProjectFile.EventRelationshipType.FAULT_FAULT_ABUT",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع_FAULT_FAULT_SPLAY": "LoopProjectFile.LoopProjectFile.EventRelationshipType.FAULT_FAULT_SPLAY",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع_FAULT_FAULT_وفيربرينت": "LoopProjectFile.LoopProjectFile.EventRelationshipType.FAULT_FAULT_OVERPRINT",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع_FAULT_ستراتا": "LoopProjectFile.LoopProjectFile.EventRelationshipType.FAULT_STRATA",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع_ستراتا_ستراتا": "LoopProjectFile.LoopProjectFile.EventRelationshipType.STRATA_STRATA",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_ريلاتيونشيب_نوع_ينفاليدتيب": "LoopProjectFile.LoopProjectFile.EventRelationshipType.INVALIDTYPE",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع_ديسكونتينويتيفينت": "LoopProjectFile.LoopProjectFile.EventType.DISCONTINUITYEVENT",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع_ستراتيجرافيكلير": "LoopProjectFile.LoopProjectFile.EventType.STRATIGRAPHICLAYER",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع_فاولتيفينت": "LoopProjectFile.LoopProjectFile.EventType.FAULTEVENT",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع_فولديفينت": "LoopProjectFile.LoopProjectFile.EventType.FOLDEVENT",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع_فولياتيونسيفينت": "LoopProjectFile.LoopProjectFile.EventType.FOLIATIONSEVENT",
    "لوب_بروجيكت_ملف_لوب_بروجيكت_ملف_يفينت_نوع_ينفاليديفينت": "LoopProjectFile.LoopProjectFile.EventType.INVALIDEVENT",
}

IMPORT_MODULES = ['LoopProjectFile', 'LoopProjectFile.DataCollection', 'LoopProjectFile.Extents', 'LoopProjectFile.ExtractedInformation', 'LoopProjectFile.GeophysicalModels', 'LoopProjectFile.LoopProjectFile', 'LoopProjectFile.LoopProjectFileUtils', 'LoopProjectFile.Permutations', 'LoopProjectFile.ProbabilityModels', 'LoopProjectFile.StructuralModels', 'LoopProjectFile.projectfile', 'LoopProjectFile.version']
IMPORT_CHECK = r"(?<![\w.])(?:LoopProjectFile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOOPPROJECTFILE_HELP = [
    "# loopprojectfile - مكتبة LoopProjectFile للغة APL",
]

_LOOPPROJECTFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loopprojectfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOOPPROJECTFILE_CONSTS:
        return LOOPPROJECTFILE_CONSTS[word]
    if word in LOOPPROJECTFILE_FUNCS:
        return LOOPPROJECTFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOOPPROJECTFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOOPPROJECTFILE_TOKEN.sub(_loopprojectfile_replace, text)
