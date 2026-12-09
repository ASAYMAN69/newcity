import type { Metadata } from 'next';
import { HouseListings } from '@/components/house-listings';
import { IndexTemplate } from '@/components/layout/index-template';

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
    <IndexTemplate
      container="wide"
      title={
        <>
          Find Your{' '}
          <span className="text-primary">
            New Home
          </span>
        </>
      }
      description="Browse houses and apartments for monthly or nightly stays, and settle into your new city with ease."
    >
      <HouseListings initialFilter={initialFilter} />
    </IndexTemplate>
  );
}
