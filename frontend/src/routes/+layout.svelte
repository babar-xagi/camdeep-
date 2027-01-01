<script lang="ts">
	import '../app.css';
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { clearSession, getStoredUser, type User } from '#lib/auth';

	let { children } = $props();
	let user = $state<User | null>(null);
	let menuOpen = $state(false);

	const links = [
		{ href: '/', label: 'Home' },
		{ href: '/about', label: 'About' },
		{ href: '/skills', label: 'Skills' },
		{ href: '/programs', label: 'Programs' },
		{ href: '/schools', label: 'Schools' },
		{ href: '/resources', label: 'Resources' },
		{ href: '/blog', label: 'Blog' }
	];

	onMount(() => {
		user = getStoredUser();
	});

	function logout() {
		clearSession();
		user = null;
		window.location.href = '/';
	}

	function isActive(href: string) {
		return href === '/' ? page.url.pathname === '/' : page.url.pathname.startsWith(href);
	}
</script>

<svelte:head>
	<title>CAMDEEP</title>
	<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
	<link rel="icon" href="/favicon.ico" sizes="any" />
</svelte:head>

<div class="min-h-screen text-ink">
	<header class="sticky top-0 z-40 px-3 pt-3">
		<div class="mx-auto flex max-w-6xl items-center justify-between rounded-full border border-navy/8 bg-white/75 px-4 py-3 shadow-[0_10px_40px_rgb(18_32_58_/_0.08)] backdrop-blur-xl">
			<a href="/" class="flex items-center gap-2 font-display text-xl tracking-tight text-navy">
				<span class="grid h-9 w-9 place-items-center rounded-full bg-navy text-sm text-gold">C</span>
				CAMDEEP
			</a>
			<nav class="hidden items-center gap-1 rounded-full bg-sand/80 p-1 md:flex">
				{#each links as link}
					<a
						href={link.href}
						aria-current={isActive(link.href) ? 'page' : undefined}
						class="rounded-full px-3 py-1.5 text-sm font-semibold {isActive(link.href)
							? 'bg-white text-navy shadow-sm'
							: 'text-navy/65 hover:text-navy'}"
					>
						{link.label}
					</a>
				{/each}
			</nav>
			<div class="hidden items-center gap-3 md:flex">
				{#if user}
					<a href="/profile" class="text-sm font-semibold text-navy">{user.full_name}</a>
					<button class="btn btn-dark px-4 py-2 text-sm" onclick={logout}>Log out</button>
				{:else}
					<a href="/login" class="text-sm font-semibold text-navy">Log in</a>
					<a href="/register" class="btn btn-primary px-4 py-2 text-sm">Join</a>
				{/if}
			</div>
			<button
				class="grid h-10 w-10 place-items-center rounded-full bg-sand md:hidden"
				onclick={() => (menuOpen = !menuOpen)}
				aria-label="Open menu"
			>
				☰
			</button>
		</div>
		{#if menuOpen}
			<div class="mx-auto mt-2 max-w-6xl space-y-2 rounded-3xl border border-navy/8 bg-white/95 p-4 shadow-lg md:hidden">
				{#each links as link}
					<a
						href={link.href}
						aria-current={isActive(link.href) ? 'page' : undefined}
						class="block rounded-2xl px-3 py-2 font-semibold {isActive(link.href) ? 'bg-navy text-white' : ''}"
						onclick={() => (menuOpen = false)}
					>
						{link.label}
					</a>
				{/each}
				{#if user}
					<a href="/profile" class="block rounded-2xl px-3 py-2 font-semibold">Profile</a>
					<button class="px-3 py-2 font-semibold" onclick={logout}>Log out</button>
				{:else}
					<a href="/login" class="block rounded-2xl px-3 py-2 font-semibold">Log in</a>
					<a href="/register" class="block rounded-2xl px-3 py-2 font-semibold">Join</a>
				{/if}
			</div>
		{/if}
	</header>

	<main>
		{@render children()}
	</main>

	<footer class="mt-20 px-3 pb-4">
		<div class="mx-auto grid max-w-6xl gap-8 rounded-[2rem] bg-navy px-6 py-12 text-white md:grid-cols-4">
			<div>
				<p class="font-display text-2xl text-gold">CAMDEEP</p>
				<p class="mt-3 text-sm text-white/70">A real-world educational framework with global competencies.</p>
			</div>
			<div>
				<p class="font-semibold">Explore</p>
				<div class="mt-3 space-y-2 text-sm text-white/70">
					<a href="/skills" class="block hover:text-white">Skills</a>
					<a href="/programs" class="block hover:text-white">Programs</a>
					<a href="/schools" class="block hover:text-white">Partner schools</a>
				</div>
			</div>
			<div>
				<p class="font-semibold">Resources</p>
				<div class="mt-3 space-y-2 text-sm text-white/70">
					<a href="/blog" class="block hover:text-white">Blog</a>
					<a href="/faq" class="block hover:text-white">FAQ</a>
					<a href="/contact" class="block hover:text-white">Contact</a>
					<a href="/certificates" class="block hover:text-white">Verify a certificate</a>
				</div>
			</div>
			<div class="text-sm text-white/70">
				<p>Lahore, Pakistan</p>
				<p class="mt-2">+92 316 8494258</p>
				<p>info@camdeep.edu</p>
			</div>
		</div>
	</footer>
</div>
