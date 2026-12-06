import path from 'node:path';
import { fileURLToPath } from 'node:url';

/** 仓根：本文件在 src/config/ 下，向上两级 */
export const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
