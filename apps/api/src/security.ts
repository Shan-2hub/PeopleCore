import jwt from 'jsonwebtoken'; import crypto from 'crypto'; import { env } from './config'; import { AuthUser } from './types';
export function accessToken(user:AuthUser){return jwt.sign({sub:user.id,organizationId:user.organizationId,email:user.email,name:user.name,role:user.role},env.JWT_ACCESS_SECRET,{expiresIn:env.ACCESS_TOKEN_TTL as jwt.SignOptions['expiresIn']});}
export function refreshToken(){return crypto.randomBytes(48).toString('base64url');}
export function hashToken(value:string){return crypto.createHash('sha256').update(value).digest('hex');}
export function safeUser(u:any){return {id:u.id,organizationId:u.organizationId,organizationName:u.organization?.name,email:u.email,name:u.name,role:u.role};}
