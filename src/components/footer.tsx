import Link from 'next/link';
import { LogoMark } from './logo-mark';
import { PageContainer } from './layout/page-container';
import { Button } from './ui/button';
import { Facebook, Twitter, Instagram } from 'lucide-react';

const footerLinkClass =
  'text-sm text-muted-foreground underline-offset-4 transition-colors duration-motion-fast ease-expo hover:text-foreground hover:underline focus-visible:text-foreground';

export function Footer() {
  const Logo = () => (
    <div className="flex items-center">
      <LogoMark className="mr-2 h-10 w-10 text-primary" />
      <span className="font-headline text-2xl font-bold tracking-tight text-primary">
        New City
      </span>
    </div>
  );

  return (
    <footer className="surface-inset mt-section border-t">
      <PageContainer variant="wide" className="py-section-sm">
        <div className="grid grid-cols-1 gap-8 md:grid-cols-12">
          <div className="md:col-span-4">
            <Link href="/" className="mb-4 inline-block">
              <Logo />
            </Link>
            <p className="text-muted-foreground text-sm max-w-xs">
              Making your move to a new city seamless and stress-free. Your one-stop solution for relocation.
            </p>
          </div>
          <nav aria-label="Services" className="md:col-span-3">
            <h3 className="mb-4 text-lg font-semibold">Services</h3>
            <ul className="space-y-2">
              <li><Link href="/rentals" className={footerLinkClass}>Rent a House</Link></li>
              <li><Link href="/catering" className={footerLinkClass}>Catering</Link></li>
              <li><Link href="/furniture" className={footerLinkClass}>Furniture</Link></li>
              <li><Link href="/assistant" className={footerLinkClass}>Local Assistants</Link></li>
              <li><Link href="/student-support" className={footerLinkClass}>Student Support</Link></li>
            </ul>
          </nav>
           <div className="md:col-span-2">
            <h3 className="mb-4 text-lg font-semibold">About</h3>
            <ul className="space-y-2">
              <li><Link href="/#portfolio" className={footerLinkClass}>About Us</Link></li>
              <li><Link href="/#reviews" className={footerLinkClass}>Testimonials</Link></li>
               <li><a href="mailto:contact@newcity.com" className={footerLinkClass}>Contact Us</a></li>
            </ul>
          </div>
          <div className="md:col-span-3">
            <h3 className="mb-4 text-lg font-semibold">Follow Us</h3>
            <div className="flex items-center gap-4">
                <Button variant="ghost" size="icon" asChild>
                    <a href="#" aria-label="Facebook" className="rounded-full hover:bg-accent/15 focus-visible:bg-accent/15">
                        <Facebook className="h-5 w-5" />
                    </a>
                </Button>
                 <Button variant="ghost" size="icon" asChild>
                    <a href="#" aria-label="Twitter" className="rounded-full hover:bg-accent/15 focus-visible:bg-accent/15">
                        <Twitter className="h-5 w-5" />
                    </a>
                </Button>
                 <Button variant="ghost" size="icon" asChild>
                    <a href="#" aria-label="Instagram" className="rounded-full hover:bg-accent/15 focus-visible:bg-accent/15">
                        <Instagram className="h-5 w-5" />
                    </a>
                </Button>
            </div>
          </div>
        </div>
        <div className="mt-section-sm border-t pt-8 text-center text-sm text-muted-foreground">
            <p>&copy; {new Date().getFullYear()} New City. All rights reserved.</p>
        </div>
      </PageContainer>
    </footer>
  );
}
