import { ListController } from "@web/views/list/list_controller";

export class CrmLeadListRetryController extends ListController {
    setup() {
    super.setup();
    }

    /**
     * Función que se ejecuta al hacer clic en el botón "Reintentar".
     * Abre un wizard para reintentar oportunidades perdidas.
     */
    onClickRetry() {
        this.actionService.doAction({
            type: "ir.actions.act_window",
            name: "Retry Lost Opportunities",
            res_model: "crm.lead.retry.wizard",
            view_mode: "form",
            view_type: "form",
            target: "new",
            views: [[false, "form"]],
            res_id: false,
        });
    }
}
