import { registry } from "@web/core/registry";
import { kanbanView } from "@web/views/kanban/kanban_view";
import { CrmLeadKanbanRetryController } from "./crm_lead_kanban_retry_controller";

export const crmLeadKanbanRetryView  = {
    ...kanbanView,
    Controller: CrmLeadKanbanRetryController,
    buttonTemplate: 'crm_opportunity_retry.KanbanView.RetryButton'
};

registry.category("views").add("crm_lead_kanban_retry", crmLeadKanbanRetryView );