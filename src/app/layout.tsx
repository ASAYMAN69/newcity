import type { Metadata } from 'next';
import { Bricolage_Grotesque, Hind_Siliguri } from 'next/font/google';
import './globals.css';

const displayFont = Bricolage_Grotesque({
  subsets: ['latin'],
  variable: '--font-display',
  display: 'swap',
});

const bodyFont = Hind_Siliguri({
  subsets: ['latin', 'bengali'],
  variable: '--font-body',
  weight: ['400', '500', '600', '700'],
  display: 'swap',
});
import { Toaster } from '@/components/ui/toaster';
import { Header } from '@/components/header';
import { ThemeProvider } from '@/components/theme-provider';
import { Footer } from '@/components/footer';

export const metadata: Metadata = {
  metadataBase: new URL('https://newcity.asayman.xyz'),
  title: 'New City',
  description: 'Your guide to settling in a new city.',
  openGraph: {
    title: 'New City',
    description: 'Your guide to settling in a new city.',
    url: 'https://newcity.asayman.xyz',
    siteName: 'New City',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'New City',
    description: 'Your guide to settling in a new city.',
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`${displayFont.variable} ${bodyFont.variable} font-body antialiased`}>
        <ThemeProvider
          attribute="class"
          defaultTheme="system"
          enableSystem
          disableTransitionOnChange
        >
          <a
            href="#main-content"
            className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-[100] focus:rounded-md focus:bg-primary focus:px-4 focus:py-2 focus:text-primary-foreground"
          >
            Skip to main content
          </a>
          <div className="flex min-h-screen flex-col">
            <Header />
            <main id="main-content" tabIndex={-1} className="flex-grow outline-none">{children}</main>
            <Footer />
          </div>
          <Toaster />
        </ThemeProvider>
      </body>
    </html>
  );
}
