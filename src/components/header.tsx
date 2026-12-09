
'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { ThemeToggle } from './theme-toggle';
import { LogoMark } from './logo-mark';
import { PageContainer } from './layout/page-container';
import { cn } from '@/lib/utils';
import { NavigationMenu, NavigationMenuItem, NavigationMenuList, NavigationMenuLink, NavigationMenuTrigger, NavigationMenuContent } from './ui/navigation-menu';
import { buttonVariants } from './ui/button';
import { useIsMobile } from '@/hooks/use-mobile';
import { Sheet, SheetContent, SheetTrigger, SheetClose, SheetTitle, SheetDescription } from './ui/sheet';
import { Button } from './ui/button';
import { Menu, X } from 'lucide-react';
import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from "@/components/ui/accordion"


export function Header() {
  const isMobile = useIsMobile();
  const pathname = usePathname();
  const [isSheetOpen, setIsSheetOpen] = React.useState(false);

  const isHomePage = pathname === '/';

  const Logo = () => (
    <>
      <LogoMark className="mr-2 h-10 w-10 text-primary" />
      <span className="font-headline text-2xl font-bold tracking-tight text-primary">
        New City
      </span>
    </>
  );

  if (isMobile) {
    return (
      <header className="sticky top-0 z-50 w-full border-b border-border/60 bg-background">
        <PageContainer variant="wide" className="grid h-16 grid-cols-[2.5rem_1fr_2.5rem] items-center">
          <div className="w-10">
            {!isHomePage && (
              <Sheet open={isSheetOpen} onOpenChange={setIsSheetOpen}>
                <SheetTrigger asChild>
                  <Button variant="ghost" size="icon">
                    <Menu className="h-6 w-6" />
                    <span className="sr-only">Open menu</span>
                  </Button>
                </SheetTrigger>
                <SheetContent side="left" className="w-full max-w-sm">
                    <SheetTitle className="sr-only">Menu</SheetTitle>
                    <SheetDescription className="sr-only">Site navigation</SheetDescription>
                    <div className="flex justify-between items-center mb-6">
                        <Link href="/" onClick={() => setIsSheetOpen(false)} className="flex items-center">
                          <Logo />
                        </Link>
                        <SheetClose asChild>
                             <Button variant="ghost" size="icon">
                                <X className="h-6 w-6" />
                                <span className="sr-only">Close menu</span>
                            </Button>
                        </SheetClose>
                    </div>
                  <nav className="flex flex-col space-y-2">
                     <Accordion type="single" collapsible className="w-full">
                        <AccordionItem value="item-1" className="border-none">
                            <AccordionTrigger className={cn(buttonVariants({ variant: "ghost" }), "justify-between text-base font-normal")}>Residence</AccordionTrigger>
                            <AccordionContent className="pb-0 pl-4">
                                <div className="flex flex-col space-y-1">
                                    <Link href="/rentals?type=monthly" className={cn(buttonVariants({ variant: "ghost" }), "justify-start text-base font-normal")} onClick={() => setIsSheetOpen(false)}>
                                        Per Month
                                    </Link>
                                    <Link href="/rentals?type=nightly" className={cn(buttonVariants({ variant: "ghost" }), "justify-start text-base font-normal")} onClick={() => setIsSheetOpen(false)}>
                                        Per Night
                                    </Link>
                                </div>
                            </AccordionContent>
                        </AccordionItem>
                    </Accordion>
                    <Link href="/catering" className={cn(buttonVariants({ variant: "ghost" }), "justify-start text-base font-normal")} onClick={() => setIsSheetOpen(false)}>
                      Catering
                    </Link>
                    <Link href="/furniture" className={cn(buttonVariants({ variant: "ghost" }), "justify-start text-base font-normal")} onClick={() => setIsSheetOpen(false)}>
                      Furniture
                    </Link>
                     <Link href="/student-support" className={cn(buttonVariants({ variant: "ghost" }), "justify-start text-base font-normal")} onClick={() => setIsSheetOpen(false)}>
                      Student Support
                    </Link>
                    <Link href="/assistant" className={cn(buttonVariants({ variant: "ghost" }), "justify-start text-base font-normal")} onClick={() => setIsSheetOpen(false)}>
                      Local Assistants
                    </Link>
                     <div className="pt-4">
                        <ThemeToggle />
                    </div>
                  </nav>
                </SheetContent>
              </Sheet>
            )}
          </div>
          
          <div className="flex-1 flex justify-center">
            <Link href="/" className="flex items-center">
                <Logo />
            </Link>
          </div>
          
          <div className="w-10 justify-self-end">
            {isHomePage && <ThemeToggle />}
          </div>
        </PageContainer>
      </header>
    );
  }

  return (
    <header className="sticky top-0 z-50 w-full border-b border-border/60 bg-background">
      <PageContainer variant="wide" className="grid h-16 grid-cols-[auto_1fr_auto] items-center">
        <Link href="/" className="flex items-center">
           <Logo />
        </Link>

        <div className="flex items-center gap-4 justify-self-end">
          {!isHomePage && (
            <NavigationMenu>
              <NavigationMenuList>
                  <NavigationMenuItem>
                      <NavigationMenuTrigger>Residence</NavigationMenuTrigger>
                      <NavigationMenuContent>
                          <ul className="grid w-[400px] gap-3 p-4 md:w-[200px] lg:w-[250px] ">
                               <ListItem href="/rentals?type=monthly" title="Per Month">
                                  Find your next home for a long-term stay.
                              </ListItem>
                              <ListItem href="/rentals?type=nightly" title="Per Night">
                                  Book a short stay for your vacation or trip.
                              </ListItem>
                          </ul>
                      </NavigationMenuContent>
                  </NavigationMenuItem>
                <NavigationMenuItem>
                    <NavigationMenuLink asChild className={cn(buttonVariants({ variant: "ghost" }), "transition-colors text-foreground")}>
                      <Link href="/catering" aria-current={
                          pathname === '/catering' || pathname.startsWith('/catering/') ? 'page' : undefined
                        } className={cn((pathname === '/catering' || pathname.startsWith('/catering/')) && 'bg-secondary font-medium')}>
                        Catering
                      </Link>
                    </NavigationMenuLink>
                </NavigationMenuItem>
                <NavigationMenuItem>
                    <NavigationMenuLink asChild className={cn(buttonVariants({ variant: "ghost" }), "transition-colors text-foreground")}>
                      <Link href="/furniture" aria-current={
                          pathname === '/furniture' || pathname.startsWith('/furniture/') ? 'page' : undefined
                        } className={cn((pathname === '/furniture' || pathname.startsWith('/furniture/')) && 'bg-secondary font-medium')}>
                        Furniture
                      </Link>
                    </NavigationMenuLink>
                </NavigationMenuItem>
                 <NavigationMenuItem>
                    <NavigationMenuLink asChild className={cn(buttonVariants({ variant: "ghost" }), "transition-colors text-foreground")}>
                      <Link href="/student-support" aria-current={
                          pathname === '/student-support' || pathname.startsWith('/student-support/') ? 'page' : undefined
                        } className={cn((pathname === '/student-support' || pathname.startsWith('/student-support/')) && 'bg-secondary font-medium')}>
                        Student Support
                      </Link>
                    </NavigationMenuLink>
                </NavigationMenuItem>
                <NavigationMenuItem>
                    <NavigationMenuLink asChild className={cn(buttonVariants({ variant: "ghost" }), "transition-colors text-foreground")}>
                      <Link href="/assistant" aria-current={
                          pathname === '/assistant' || pathname.startsWith('/assistant/') ? 'page' : undefined
                        } className={cn((pathname === '/assistant' || pathname.startsWith('/assistant/')) && 'bg-secondary font-medium')}>
                        Local Assistants
                      </Link>
                    </NavigationMenuLink>
                </NavigationMenuItem>
              </NavigationMenuList>
            </NavigationMenu>
          )}
          <ThemeToggle />
        </div>
      </PageContainer>
    </header>
  );
}

const ListItem = React.forwardRef<
  React.ElementRef<"a">,
  React.ComponentPropsWithoutRef<"a">
>(({ className, title, children, ...props }, ref) => {
  return (
    <li>
      <NavigationMenuLink asChild>
        <Link
          href={props.href || '/'}
          ref={ref}
          className={cn(
            "block select-none space-y-1 rounded-md p-3 leading-none no-underline outline-none transition-colors",
            className
          )}
          {...props}
        >
          <div className="text-sm font-medium leading-none">{title}</div>
          <p className="line-clamp-2 text-sm leading-snug text-muted-foreground">
            {children}
          </p>
        </Link>
      </NavigationMenuLink>
    </li>
  )
})
ListItem.displayName = "ListItem"
