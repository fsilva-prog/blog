// Fecha de vigencia de un texto legal (p. ej. /privacidad): el día, en hora de Chile, del commit de la historia
// principal (--first-parent) que cambió por última vez ese archivo. Como cada push a main publica, ese día es el día
// en que se publicó esa versión; las publicaciones posteriores de otras cosas no la mueven y nadie la escribe a mano.
// Para que el día sea el de la publicación, la rama se fusiona a main con un commit de fusión (git merge --no-ff).
// Falla el build si la historia está recortada (checkout superficial) o si el archivo no tiene historia: mejor no
// publicar que publicar una fecha equivocada. Corre solo al construir (Node), nunca en el navegador.
import { execFileSync } from 'node:child_process';

const git = (args: string[]): string =>
  execFileSync('git', args, {
    encoding: 'utf8',
    env: { ...process.env, TZ: 'America/Santiago' },
  }).trim();

export function fechaVigencia(archivo: string): string {
  if (git(['rev-parse', '--is-shallow-repository']) === 'true') {
    throw new Error(`vigencia de ${archivo}: la historia de git está recortada (usar fetch-depth: 0)`);
  }
  const dia = git(['log', '--first-parent', '-1', '--date=format-local:%Y-%m-%d', '--format=%cd', '--', archivo]);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(dia)) throw new Error(`vigencia de ${archivo}: sin historia en git`);
  return dia;
}

const MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];

/** 2026-12-01 → «1 de diciembre de 2026». */
export function fechaLarga(dia: string): string {
  const [a, m, d] = dia.split('-').map(Number);
  return `${d} de ${MESES[(m ?? 1) - 1]} de ${a}`;
}
