import { cn } from '@/lib/utils';

/**
 * Site mark: the user's exact tower artwork (viewBox 0 0 512 512).
 * Tower + two platforms with transparent window/entrance cutouts,
 * combined in one path with fillRule="evenodd" so holes show the
 * theme/badge color through. Fill is currentColor (light/dark adaptive).
 */
export function LogoMark({ className }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 512 512"
      aria-hidden="true"
      focusable="false"
      className={cn('h-9 w-9 shrink-0', className)}
    >
      <path
        fill="currentColor"
        fillRule="evenodd"
        d="M176 64 H336 V112 H352 V352 H336 V400 H176 V352 H160 V112 H176 Z
           M112 400 H400 V424 H112 Z
           M144 448 H368 V472 H144 Z
           M200 88 H312 V104 H200 Z
           M200 128 H224 V160 H200 Z M244 128 H268 V160 H244 Z M288 128 H312 V160 H288 Z
           M200 184 H224 V216 H200 Z M244 184 H268 V216 H244 Z M288 184 H312 V216 H288 Z
           M200 240 H224 V272 H200 Z M244 240 H268 V272 H244 Z M288 240 H312 V272 H288 Z
           M200 296 H224 V328 H200 Z M244 296 H268 V328 H244 Z M288 296 H312 V328 H288 Z
           M200 352 H312 V376 H200 Z
           M232 344 H280 V400 H232 Z"
      />
    </svg>
  );
}
