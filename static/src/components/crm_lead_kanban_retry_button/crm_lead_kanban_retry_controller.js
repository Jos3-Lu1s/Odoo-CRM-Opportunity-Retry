import { KanbanController } from "@web/views/kanban/kanban_controller";

export class CrmLeadKanbanRetryController extends KanbanController {
    setup() {
        super.setup();
    }

    onClickRetry(){
        this.actionService.doAction({
            type:'ir.actions.act_window',
            name:'Retry Lost Opportunities',
            res_model: 'crm.lead.retry.wizard',
            view_mode:'form',
            view_type:'form',
            target:'new',
            views:[[false, 'form']],
            res_id:false,
        })
    }
}