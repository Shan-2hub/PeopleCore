import { Request } from 'express';
import { Role } from '@prisma/client';
export type AuthUser={id:string;organizationId:string;email:string;name:string;role:Role};
export type AuthedRequest=Request & {user?:AuthUser;requestId?:string};
