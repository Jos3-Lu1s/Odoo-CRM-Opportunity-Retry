import { registry } from "@web/core/registry";
import { listView } from "@web/views/list/list_view";
import { CrmLeadListRetryController } from "./crm_lead_list_retry_controller";

export const crmLeadKanbanRetryView = {
    ...listView,
    Controller: CrmLeadListRetryController,
    buttonTemplate: 'crm_opportunity_retry.ListView.RetryButton'
};

registry.category("views").add("crm_lead_list_retry", crmLeadKanbanRetryView);