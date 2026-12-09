import type { Metadata } from 'next';
import { HouseListings } from '@/components/house-listings';

export const metadata: Metadata = {
  title: 'Rentals | New City',
  description:
    'Browse houses and apartments for monthly and nightly rent across Bangladesh. Your guide to settling in a new city.',
  openGraph: {
    title: 'Rentals | New City',
    description:
      'Browse houses and apartments for monthly and nightly rent across Bangladesh. Your guide to settling in a new city.',
    url: 'https://newcity.asayman.xyz/rentals',
    siteName: 'New City',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Rentals | New City',
    description:
      'Browse houses and apartments for monthly and nightly rent across Bangladesh. Your guide to settling in a new city.',
  },
};

type RentalsPageProps = {
  searchParams?: Promise<{ type?: string | string[] }>;
};

export default async function RentalsPage({ searchParams }: RentalsPageProps) {
  const params = (await searchParams) ?? {};
  const type = Array.isArray(params.type) ? params.type[0] : params.type;
  const initialFilter =
    type === 'monthly' || type === 'nightly' ? type : 'all';

  return (
    <div className="container mx-auto max-w-7xl px-4 py-10 sm:py-12">
      <div className="text-center mb-12">
        <h1 className="text-balance text-4xl font-extrabold tracking-tight md:text-5xl">
          Find Your{' '}
          <span className="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
            New Home
          </span>
        </h1>
        <p className="mx-auto mt-4 max-w-2xl text-pretty text-muted-foreground">
          Browse houses and apartments for monthly or nightly stays, and
          settle into your new city with ease.
        </p>
      </div>
      <HouseListings initialFilter={initialFilter} />
    </div>
  );
}
