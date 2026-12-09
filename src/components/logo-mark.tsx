import { cn } from '@/lib/utils';

/**
 * Site mark: stepped tower silhouette with transparent window/door cutouts.
 * Fill is currentColor so it adapts to light/dark themes via text color.
 * Path data is isolated here so the user's supplied tower artwork can be
 * dropped in without touching header/footer.
 */
export function LogoMark({ className }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 48 48"
      aria-hidden="true"
      focusable="false"
      className={cn('h-9 w-9 shrink-0', className)}
    >
      <path
        fill="currentColor"
        fillRule="evenodd"
        d="M15 46 V15 h3 V10 h8 V6 h3 v4 h3 v8 h4 v28 Z
           M20.5 16 h7 v4 h-7 Z M20.5 23 h7 v4 h-7 Z M20.5 30 h7 v4 h-7 Z
           M23 46 v-7 a3.5 3.5 0 0 1 7 0 V46 Z"
      />
    </svg>
  );
}
