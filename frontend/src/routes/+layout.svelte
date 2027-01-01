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

<div class="min-h-screen bg-paper text-ink">
	<header class="sticky top-0 z-40 border-b border-navy/10 bg-paper/90 backdrop-blur">
		<div class="mx-auto flex max-w-6xl items-center justify-between px-4 py-4">
			<a href="/" class="font-display text-2xl tracking-tight text-navy">CAMDEEP</a>
			<nav class="hidden items-center gap-6 md:flex">
				{#each links as link}
					<a
						href={link.href}
						class="text-sm font-semibold {isActive(link.href) ? 'text-blue' : 'text-navy/70 hover:text-navy'}"
					>
						{link.label}
					</a>
				{/each}
			</nav>
			<div class="hidden items-center gap-3 md:flex">
				{#if user}
					<a href="/profile" class="text-sm font-semibold text-navy">{user.full_name}</a>
					<button class="rounded-full bg-navy px-4 py-2 text-sm font-semibold text-white" onclick={logout}>
						Log out
					</button>
				{:else}
					<a href="/login" class="text-sm font-semibold text-navy">Log in</a>
					<a href="/register" class="rounded-full bg-blue px-4 py-2 text-sm font-semibold text-white">Join</a>
				{/if}
			</div>
			<button class="md:hidden" onclick={() => (menuOpen = !menuOpen)} aria-label="Open menu">☰</button>
		</div>
		{#if menuOpen}
			<div class="space-y-3 border-t border-navy/10 px-4 py-4 md:hidden">
				{#each links as link}
					<a href={link.href} class="block font-semibold" onclick={() => (menuOpen = false)}>{link.label}</a>
				{/each}
				{#if user}
					<a href="/profile" class="block font-semibold">Profile</a>
					<button class="font-semibold" onclick={logout}>Log out</button>
				{:else}
					<a href="/login" class="block font-semibold">Log in</a>
					<a href="/register" class="block font-semibold">Join</a>
				{/if}
			</div>
		{/if}
	</header>

	<main>
		{@render children()}
	</main>

	<footer class="mt-20 bg-navy text-white">
		<div class="mx-auto grid max-w-6xl gap-8 px-4 py-12 md:grid-cols-4">
			<div>
				<p class="font-display text-2xl text-gold">CAMDEEP</p>
				<p class="mt-3 text-sm text-white/70">A real-world educational framework with global competencies.</p>
			</div>
			<div>
				<p class="font-semibold">Explore</p>
				<div class="mt-3 space-y-2 text-sm text-white/70">
					<a href="/skills" class="block">Skills</a>
					<a href="/programs" class="block">Programs</a>
					<a href="/schools" class="block">Partner schools</a>
				</div>
			</div>
			<div>
				<p class="font-semibold">Resources</p>
				<div class="mt-3 space-y-2 text-sm text-white/70">
					<a href="/blog" class="block">Blog</a>
					<a href="/faq" class="block">FAQ</a>
					<a href="/contact" class="block">Contact</a>
					<a href="/certificates" class="block">Verify a certificate</a>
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
