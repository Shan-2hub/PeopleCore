import {prisma} from './db'; import {AuthedRequest} from './types';
export async function audit(req:AuthedRequest,action:string,entityType:string,entityId?:string,metadata?:any){if(!req.user)return;await prisma.auditLog.create({data:{organizationId:req.user.organizationId,actorId:req.user.id,action,entityType,entityId,metadata,requestId:req.requestId,ipAddress:req.ip}})}
